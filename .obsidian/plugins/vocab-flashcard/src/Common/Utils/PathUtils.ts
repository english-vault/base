// Folder of a vault path: "TOEIC/Part 1/Test 1.md" → "TOEIC/Part 1"
export function parentFolder(path: string): string {
    const lastSlash = path.lastIndexOf("/");
    if (lastSlash < 0) {
        return "";
    }
    return path.slice(0, lastSlash);
}

// Resolve a relative link against a folder, handling "." and "..":
// ("TOEIC/Part 1", "../assets/a.webp") → "TOEIC/assets/a.webp"
export function resolveRelativePath(folder: string, link: string): string {
    const parts = folder.split("/").filter((part) => part !== "");
    for (const part of link.split("/")) {
        if (part === "" || part === ".") {
            continue;
        }
        if (part === "..") {
            parts.pop();
        } else {
            parts.push(part);
        }
    }
    return parts.join("/");
}
