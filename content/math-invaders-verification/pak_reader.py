"""Minimal read-only PAK index parser for local lawful game data; no media extraction."""
from __future__ import annotations
import struct
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class PakEntry:
    archive: Path
    name: str
    offset: int
    size: int

def parse_pak(archive: Path) -> tuple[bytes, list[PakEntry]]:
    data = archive.read_bytes()
    if len(data) < 72:
        raise ValueError(f"{archive}: archive is too small")

    # The first DWORD is the file count. The table has one additional sentinel
    # record whose offset marks the end of the final file; its filename field
    # may contain arbitrary bytes.
    file_count = struct.unpack_from("<I", data, 0)[0]
    slot_count = file_count + 1
    table_end = 4 + slot_count * 68
    if file_count > 100_000 or table_end > len(data):
        raise ValueError(f"{archive}: invalid file table")

    names: list[str] = []
    offsets: list[int] = []
    for index in range(slot_count):
        record_offset = 4 + index * 68
        raw_name = data[record_offset : record_offset + 64].split(b"\0", 1)[0]
        if index < file_count:
            try:
                name = raw_name.decode("ascii")
            except UnicodeDecodeError as error:
                raise ValueError(
                    f"{archive}: invalid filename at table index {index}"
                ) from error
        else:
            name = ""
        file_offset = struct.unpack_from("<I", data, record_offset + 64)[0]
        names.append(name)
        offsets.append(file_offset)

    if offsets != sorted(offsets):
        raise ValueError(f"{archive}: file offsets are not sorted")
    if offsets[0] < table_end or offsets[-1] > len(data):
        raise ValueError(f"{archive}: file offset is outside the archive")

    entries = []
    for index in range(file_count):
        name = names[index]
        file_offset = offsets[index]
        next_offset = offsets[index + 1]
        entries.append(
            PakEntry(
                archive=archive,
                name=name,
                offset=file_offset,
                size=next_offset - file_offset,
            )
        )
    return data, entries
