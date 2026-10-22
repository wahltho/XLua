#!/usr/bin/env python3
"""Create a deterministic XLua aircraft-component release for the Toolkit."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path


PACKAGE_ID = "wahltho.optimized-xlua"
REPOSITORY = "https://github.com/wahltho/XLua"
SUPPORTED_PRODUCTS = ["zibo-737ng", "levelup-737ng"]
PAYLOADS = (
    ("deploy/init.lua", "init.lua", 0o644),
    ("deploy/lin_x64/xlua.xpl", "lin_x64/xlua.xpl", 0o755),
    ("deploy/mac_x64/xlua.xpl", "mac_x64/xlua.xpl", 0o755),
    ("deploy/win_x64/xlua.xpl", "win_x64/xlua.xpl", 0o755),
)
RETIRED_RUNTIME_HASHES = {
    "lin_x64/xlua.xpl": (
        "0a3e11c10987cc3bb193ea1e48e077ff4cf06b0db84e6d5e0aebb5e74ce315c5",
        "4936f803d0495aa5b98ff29c8752700cdd3f02d3a94939723382c6f14ff4a563",
        "55cf6a922c3de5329831beea55668762a7bca476cfb01c3d9d5ff5f3de806b4c",
        "7a6a109261798e2952d6a526b883a621e534a6652806b53f46a27e514358179b",
        "c229c0a8a20f72ccedfe383432b0a702a6a13e19a4185425158053cd87357a90",
        "cb0c3de75526f9c223f4b5e259028e2159356743199d6c20a0754ac72a9a81b4",
        "d94a073bd4997a7463a5a9e1ff85a52f83da4046a2bb74e4e0ddcc4988b97d69",
    ),
    "mac_x64/xlua.xpl": (
        "20f2263b016f910a9cf325a1c586027b3809038b559e707f75875eca06494bb6",
        "4747bd31ea3e127cb58b2d0e77794eb9f4d378f07a4d380d68792ad3f15fdb2e",
        "4e63fc54e3a375f72794f7d2211d4e199be1b95cb0cc40de2b322ed0c40a94ed",
        "5460a9839e7bcba092827a3ad19275944bf90c587c675fc7097ff3e58844ce97",
        "6097b6521a51cc6581b044d1521b01666317eaa17bef9e5d4876806d842d9575",
        "679a35c77aa654bd62769046a0a7187a35e9209b71889844a9521672ce407fb5",
        "fd005ba6cda8a44118b9794d9f361d719c279fc1f145e49798d81e8a2927474e",
    ),
    "win_x64/xlua.xpl": (
        "1a54a6f8d8cbe2ba8aac6e1e215bb66becaac680ad5854786b282445edb74945",
        "36d755b0794dc37214b2cdad6d35b88ef3b6c65c237a3f5973ba34ee95ff902d",
        "8d67d2dcedd5b5533f1fe3947d3796c5dcd38dad83197973ec722a2aef235c29",
        "918d2aa041de8594f08e00fbe476226377211f15288f61c6dd55ac44105d0c21",
        "92c89461278dfdad88294761f4a4aabe0309a7907e24431e86b42ecd4f5d746b",
        "bb97e36780a9fe4154f860cce04b285cf0176ec3daa4d888b03ef38d559d5b17",
        "df373fa3e44dd233850109ce4fbc692c7f709957c1e529a84d01a109d6ccce35",
    ),
    "lin_x64/xlua2.xpl": (
        "0f18299ab8e61f7dfcccf6462cc071ce2d770dc51d8622532c4194606e0b5faa",
        "d8d85f3b18e0cc6aef37262e511a9073570c885a619ffb464b81d69da3b45382",
    ),
    "mac_x64/xlua2.xpl": (
        "04e8c7c2c18656ddc413f85293060ade160296b40f8477455178bb751e491685",
        "5f556e22788e72efb02ff25bc86dcb5f875b94de0cb2b129ecd392ea121d7dae",
    ),
    "win_x64/xlua2.xpl": (
        "77b5231509c915f1dc744f28e3a0832b651179339df9d14c6d0d714bf19cf90e",
        "9c89d2d54e506f057f6cc27c9b782ff07123857a1143aeae448729d9fa552b52",
    ),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_version(repository: Path) -> str:
    source = (repository / "src/xlua.cpp").read_text(encoding="utf-8")
    match = re.search(r'^#define VERSION "([^"]+)"$', source, re.MULTILINE)
    if match is None:
        raise ValueError("Could not read VERSION from src/xlua.cpp")
    return match.group(1)


def write_archive(repository: Path, archive_path: Path, version: str) -> list[dict[str, object]]:
    version_bytes = version.encode("ascii")
    files: list[dict[str, object]] = []
    with zipfile.ZipFile(
        archive_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as archive:
        for source_relative, target_relative, mode in PAYLOADS:
            source_path = repository / source_relative
            if not source_path.is_file():
                raise FileNotFoundError(f"Required release payload is missing: {source_path}")
            payload = source_path.read_bytes()
            if target_relative.endswith("xlua.xpl") and version_bytes not in payload:
                raise ValueError(f"{source_path} does not contain expected XLua version {version}")

            archive_name = f"xlua/{target_relative}"
            info = zipfile.ZipInfo(archive_name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = mode << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, payload, compresslevel=9)
            files.append(
                {
                    "path": target_relative,
                    "size": len(payload),
                    "sha256": hashlib.sha256(payload).hexdigest(),
                }
            )
    return files


def retired_files(files: list[dict[str, object]]) -> list[dict[str, object]]:
    target_hashes = {str(entry["path"]): str(entry["sha256"]) for entry in files}
    result = []
    for path, known_hashes in RETIRED_RUNTIME_HASHES.items():
        hashes = set(known_hashes)
        if path in target_hashes:
            hashes.add(target_hashes[path])
        result.append(
            {
                "path": path,
                "optional": True,
                "sourceSha256": sorted(hashes),
            }
        )
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("dist"))
    parser.add_argument("--release-tag")
    parser.add_argument("--channel", choices=("stable", "beta"), default="stable")
    args = parser.parse_args()

    repository = Path(__file__).resolve().parents[1]
    version = source_version(repository)
    release_tag = args.release_tag or f"r{version}"
    normalized_tag = release_tag[1:] if release_tag[:1].lower() in {"r", "v"} else release_tag
    if normalized_tag != version:
        raise ValueError(
            f"Release tag {release_tag} does not match the compiled XLua version {version}"
        )
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)

    archive_path = output / f"Xlua.{version}.zip"
    manifest_path = output / f"Xlua.{version}-manifest.json"
    files = write_archive(repository, archive_path, version)
    manifest = {
        "schemaVersion": 3 if args.channel == "beta" else 1,
        "packageId": PACKAGE_ID,
        "packageVersion": version,
        "releaseTag": release_tag,
        "channel": args.channel,
        "repository": REPOSITORY,
        "installScope": "aircraftInstallation",
        "targetPath": "plugins/xlua",
        "supportedProducts": SUPPORTED_PRODUCTS,
        "restartRequired": True,
        "archive": {
            "fileName": archive_path.name,
            "rootPath": "xlua",
            "size": archive_path.stat().st_size,
            "sha256": sha256(archive_path),
        },
        "protectedPaths": ["scripts/**"],
        "files": files,
    }
    if args.channel == "beta":
        manifest["layout"] = "directory"
        manifest["supportedPlatforms"] = []
        manifest["retiredFiles"] = retired_files(files)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(archive_path)
    print(manifest_path)


if __name__ == "__main__":
    main()
