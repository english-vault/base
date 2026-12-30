import type { IncomingMessage } from "http";
import { ClipHandler } from "../Model/ClipPayload";
import { HttpError } from "../Model/HttpError";
import { toClipPayload } from "../Service/ClipPayloadService";
import { readBody } from "../Server/HttpUtils";

const CHROME_EXTENSION_ORIGIN = "chrome-extension://";

export async function handleClipRequest(req: IncomingMessage, port: number, onClip: ClipHandler): Promise<object> {
    assertLocalHost(req, port);

    const path = new URL(req.url ?? "/", "http://127.0.0.1").pathname;
    if (path === "/ping" && req.method === "GET") {
        return {
            ok: true,
        };
    }
    if (path !== "/clip") {
        throw new HttpError(404, "Không có đường dẫn này");
    }
    if (req.method !== "POST") {
        throw new HttpError(405, "Chỉ nhận POST");
    }

    assertFromChromeExtension(req);
    assertJsonContentType(req);

    const payload = toClipPayload(await readJsonBody(req));
    if (!payload) {
        throw new HttpError(400, "Thiếu text");
    }
    return onClip(payload);
}

// Security / format checks

// Block DNS rebinding: a website pointing its domain to 127.0.0.1 still sends that domain as Host
function assertLocalHost(req: IncomingMessage, port: number): void {
    const host = req.headers.host;
    if (host !== `127.0.0.1:${port}` && host !== `localhost:${port}`) {
        throw new HttpError(403, "Host không hợp lệ");
    }
}

// Any website can send requests to localhost, so only accept requests from the Chrome extension
function assertFromChromeExtension(req: IncomingMessage): void {
    if (!req.headers.origin?.startsWith(CHROME_EXTENSION_ORIGIN)) {
        throw new HttpError(403, "Chỉ nhận từ extension Chrome");
    }
}

function assertJsonContentType(req: IncomingMessage): void {
    if (!/^application\/json\b/i.test(req.headers["content-type"] ?? "")) {
        throw new HttpError(415, "Content-Type phải là application/json");
    }
}

async function readJsonBody(req: IncomingMessage): Promise<unknown> {
    try {
        return JSON.parse(await readBody(req));
    } catch (err) {
        if (err instanceof HttpError) {
            throw err;
        }
        throw new HttpError(400, "Body không phải JSON");
    }
}
