import type { Server, ServerResponse } from "http";
import { ClipHandler } from "../Model/ClipPayload";
import { HttpError } from "../Model/HttpError";
import { handleClipRequest } from "../Controller/ClipHttpController";
import { sendJson } from "./HttpUtils";
import { LOG_PREFIX } from "../../../Common/Constants/AppConstants";

// Listen only on 127.0.0.1: other machines on the network cannot connect
const LISTEN_HOST = "127.0.0.1";

export interface ClipServerOptions {
    port: number;
    onClip: ClipHandler;
    // Server error (e.g. port in use) — reported instead of crashing the plugin
    onError?: (err: NodeJS.ErrnoException) => void;
}

export interface ClipServerHandle {
    close: () => void;
}

export function startClipServer({ port, onClip, onError }: ClipServerOptions): ClipServerHandle {
    // Runtime require: built-in Node/Electron modules, left as is by esbuild (external)
    const http: typeof import("http") = require("http");

    const server: Server = http.createServer((req, res) => {
        handleClipRequest(req, port, onClip).then(
            (result) => sendJson(res, 200, result),
            (err) => sendError(res, err),
        );
    });
    server.on("error", (err: NodeJS.ErrnoException) => onError?.(err));
    server.listen(port, LISTEN_HOST);

    return {
        close: () => {
            server.close();
            // Also drop keep-alive connections so the port is freed immediately when the plugin is reloaded
            server.closeAllConnections?.();
        },
    };
}

function sendError(res: ServerResponse, err: unknown): void {
    if (err instanceof HttpError) {
        sendJson(res, err.status, {
            error: err.message,
        });
        return;
    }
    console.error(`${LOG_PREFIX} Lỗi khi nhận từ vựng`, err);
    sendJson(res, 500, {
        error: "Lỗi trong plugin",
    });
}
