import type { IncomingMessage, ServerResponse } from "http";
import { HttpError } from "../Model/HttpError";

// Max body size: one word with a few meanings, example sentences are only a few KB
const MAX_BODY_BYTES = 64 * 1024;

export function readBody(req: IncomingMessage): Promise<string> {
    return new Promise((resolve, reject) => {
        if (Number(req.headers["content-length"]) >= MAX_BODY_BYTES) {
            return reject(new HttpError(413, "Body quá lớn"));
        }

        const chunks: Buffer[] = [];
        let size = 0;

        req.on("data", (chunk: Buffer) => {
            size += chunk.length;
            if (size < MAX_BODY_BYTES) {
                chunks.push(chunk);
                return;
            }
            // Over the limit: drop the rest but keep reading so a 413 can still be sent
            req.removeAllListeners("data");
            req.resume();
            reject(new HttpError(413, "Body quá lớn"));
        });
        req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
        req.on("error", reject);
    });
}

export function sendJson(res: ServerResponse, status: number, body: object): void {
    res.writeHead(status, {
        "Content-Type": "application/json; charset=utf-8",
    });
    res.end(JSON.stringify(body));
}
