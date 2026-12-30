import { createMenuItem, removeMenuAnimated, renderPickerButton } from "../../../Common/Ui/DropdownMenu";

export interface YearPickerOptions {
    // null = "Gần đây"
    years: (number | null)[];
    selected: number | null;
    onSelect: (year: number | null) => void;
    // Report the close function of the open menu (null once closed) so the tab can close it when the tab is closed
    setCloseHandler: (close: (() => void) | null) => void;
}

function yearLabel(year: number | null): string {
    if (year === null) {
        return "Gần đây";
    }
    return String(year);
}

function yearIcon(year: number | null): string {
    if (year === null) {
        return "history";
    }
    return "calendar";
}

export function renderYearPicker(parent: HTMLElement, options: YearPickerOptions): void {
    const picker = parent.createDiv("vf-mode-picker vf-year-picker");
    const button = picker.createEl("button", {
        cls: "vf-mode-button",
    });
    renderPickerButton(button, "calendar", yearLabel(options.selected));

    let menu: HTMLElement | null = null;

    const close = (): void => {
        if (!menu) {
            return;
        }
        const el = menu;
        menu = null;
        button.removeClass("is-open");
        document.removeEventListener("mousedown", onOutside, true);
        options.setCloseHandler(null);
        removeMenuAnimated(el);
    };

    const onOutside = (evt: MouseEvent): void => {
        if (!picker.contains(evt.target as Node)) {
            close();
        }
    };

    const open = (): void => {
        menu = picker.createDiv("vf-mode-menu");
        button.addClass("is-open");
        for (const year of options.years) {
            const item = createMenuItem(menu, yearIcon(year), yearLabel(year), year === options.selected);
            item.onclick = () => {
                close();
                if (year !== options.selected) {
                    options.onSelect(year);
                }
            };
        }
        document.addEventListener("mousedown", onOutside, true);
        options.setCloseHandler(close);
    };

    button.onclick = () => {
        if (menu) {
            close();
        } else {
            open();
        }
    };
}
