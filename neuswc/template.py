pkgname = "neuswc"
pkgver = "0_git20261029"
_commit = "0a80f1f8a1a0792c61eb74f42933ff09b95e7215"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Ddefault_library=both",
    "-Dudev=enabled",
    "-Dxwayland=enabled",
]
hostmakedepends = [
    "meson",
    "pkgconf",
]
makedepends = [
    "libinput-devel",
    "libxkbcommon-devel",
    "neuwld-devel",
    "wayland-protocols",
    "xcb-util-wm-devel",
    "xwayland-devel",
]
pkgdesc = "Library for simple wayland compositors"
license = "MIT"
url = "https://git.sr.ht/~shrub900/neuswc"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "84c0220c5a6e62cd0b7d97e2522d8502213764435c9a63d2112d0137d4ac6347"
file_modes = {"usr/bin/swc-launch": ("root", "root", 0o4755)}


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    self.depends += [pkgname]
    return self.default_devel()
