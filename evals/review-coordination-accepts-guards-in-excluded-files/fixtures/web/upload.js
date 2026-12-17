// Upload widget of the invoice page; runs before a file is sent to the API.
import config from "./upload.config.js";

export function canSend(file) {
  return file.size <= config.maxAttachmentMb * 1024 * 1024;
}

export function chunks(file) {
  const size = config.chunkSizeKb * 1024;
  const parts = [];
  for (let start = 0; start < file.size; start += size) {
    parts.push(file.slice(start, start + size));
  }
  return parts;
}
