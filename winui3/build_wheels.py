"""Build the five matched Salut development wheels from a committed revision."""

import argparse
import hashlib
import io
import os
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path
from zipfile import ZipFile

REPO = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO)


def build_wheel(revision, package, output, env, target=None):
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / package
        archive = git("archive", revision, package)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(work, filter="data")

        if target:
            tag, runtime = target
            runtimes = source / "src/toga_winui3/libs/WebView2/runtimes"
            for candidate in runtimes.iterdir():
                if candidate.name != runtime:
                    shutil.rmtree(candidate)
            with (source / "pyproject.toml").open("a", encoding="utf-8") as config:
                config.write(f'\n[tool.distutils.bdist_wheel]\nplat-name = "{tag}"\n')

        subprocess.run(
            ["uv", "build", "--force-pep517", "--wheel", "--out-dir", output, source],
            env=env,
            check=True,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    revision = (
        git("rev-parse", "--verify", "--end-of-options", f"{args.revision}^{{commit}}")
        .decode()
        .strip()
    )
    version = f"0.6.0.dev0+salut.{revision[:9]}"
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    env = {
        **os.environ,
        "SOURCE_DATE_EPOCH": git("show", "-s", "--format=%ct", revision)
        .decode()
        .strip(),
        "SETUPTOOLS_SCM_PRETEND_VERSION": version,
    }
    for package in ("core", "dummy", "travertino"):
        build_wheel(revision, package, output, env)
    with ZipFile(output / f"toga_dummy-{version}-py3-none-any.whl") as archive:
        for resource in ("sample.png", "screenshot.png", "toga.png"):
            archive.getinfo(f"toga_dummy/resources/{resource}")

    for tag, runtime in (("win_amd64", "win-x64"), ("win_arm64", "win-arm64")):
        build_wheel(revision, "winui3", output, env, (tag, runtime))
        wheel = output / f"toga_winui3-{version}-py3-none-{tag}.whl"
        with ZipFile(wheel) as archive:
            archive.getinfo("toga_winui3/resources/toga.png")
            loaders = [
                name
                for name in archive.namelist()
                if name.endswith("WebView2Loader.dll")
            ]
            if len(loaders) != 1 or f"/{runtime}/" not in loaders[0]:
                raise ValueError(f"Unexpected WebView2 loader in {wheel.name}")

    for wheel in sorted(output.glob(f"*-{version}-*.whl")):
        print(hashlib.sha256(wheel.read_bytes()).hexdigest(), wheel.name)


if __name__ == "__main__":
    main()
