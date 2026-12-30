import { App, Notice, Platform } from "obsidian";
import { ClipService } from "../Service/ClipService";
import { ClipServerHandle, startClipServer } from "../Server/ClipServer";
import { LOG_PREFIX, NOTICE_PREFIX } from "../../../Common/Constants/AppConstants";

// Port the "ProMax Translate" Chrome extension sends vocabulary to
export const CLIP_PORT = 27190;

export class ClipServerController {
    private server: ClipServerHandle | null = null;
    private readonly clipService: ClipService;

    constructor(app: App) {
        this.clipService = new ClipService(app);
    }

    // The server receiving vocabulary from Chrome needs Node, which only exists on desktop
    start(): void {
        if (!Platform.isDesktopApp) {
            return;
        }
        this.server = startClipServer({
            port: CLIP_PORT,
            onClip: (payload) => this.clipService.clip(payload),
            onError: (err) => this.reportError(err),
        });
    }

    stop(): void {
        this.server?.close();
        this.server = null;
    }

    private reportError(err: NodeJS.ErrnoException): void {
        console.error(`${LOG_PREFIX} Không mở được máy chủ nhận từ vựng`, err);
        if (err.code === "EADDRINUSE") {
            new Notice(
                `${NOTICE_PREFIX}: cổng ${CLIP_PORT} đang bị chương trình khác dùng, chưa nhận được từ vựng gửi từ Chrome.`,
            );
        } else {
            new Notice(`${NOTICE_PREFIX}: không mở được máy chủ nhận từ vựng gửi từ Chrome.`);
        }
    }
}
