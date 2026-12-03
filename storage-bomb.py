import os
import zipfile

# Target uncompressed size in megabytes (MB = 1,000,000 bytes)
TARGET_SIZE_MB = 100

# Name of the output archive and the inner file
OUTPUT_ZIP = "archive.zip"
INNER_FILENAME = "payload.bin"

# Write in chunks to keep memory usage low
CHUNK_SIZE = 1024 * 1024  # 1 MB chunk


def create_compressible_zip(size_mb: int, zip_path: str, inner_name: str) -> None:
    if size_mb < 0:
        raise ValueError("Size must be zero or positive.")

    total_bytes = size_mb * 1_000_000
    chunk = b"\x00" * CHUNK_SIZE
    remaining = total_bytes

    with zipfile.ZipFile(
        zip_path, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=9
    ) as zf:
        with zf.open(inner_name, mode="w") as entry:
            while remaining > 0:
                to_write = min(CHUNK_SIZE, remaining)
                entry.write(chunk[:to_write])
                remaining -= to_write

    compressed_size = os.path.getsize(zip_path)
    print(f"Created '{zip_path}'")
    print(f"Uncompressed size: {total_bytes:,} bytes (~{size_mb} MB)")
    print(f"Compressed size:   {compressed_size:,} bytes")


if __name__ == "__main__":
    create_compressible_zip(TARGET_SIZE_MB, OUTPUT_ZIP, INNER_FILENAME)
