#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'vendor/mediatek/ims',
]

blob_fixups: blob_fixups_user_type = {
    (
        'system_ext/priv-app/ImsService/ImsService.apk'
    ): blob_fixup()
        .apktool_patch('ims-patches'),
    'system_ext/lib64/libsink-mtk.so': blob_fixup()
        .fix_soname()
        .add_needed('libaudioclient_shim.so'),
    'system_ext/lib64/libimsma.so': blob_fixup()
        .replace_needed('libsink.so', 'libsink-mtk.so'),
    # Releases camera buffers with IGraphicBufferConsumer::releaseBuffer() from
    # before bq_gl_fence_cleanup, which also took an EGLDisplay and an EGLSyncKHR;
    # load the fence into the third argument instead.
    'system_ext/lib64/libsource.so': blob_fixup()
        .binary_regex_replace(b'\x25\x00\x00\xb0\xa5\xbc\x45\xf9\x00\x01\\?\xd6', b'\x23\x00\x00\xb0\x63\xbc\x45\xf9\x00\x01\x3f\xd6')
        .binary_regex_replace(b'\x25\x00\x00\xd0\xa5\xbc\x45\xf9\x00\x01\\?\xd6', b'\x23\x00\x00\xd0\x63\xbc\x45\xf9\x00\x01\x3f\xd6')
        .binary_regex_replace(b'\x25\x00\x00\xf0\xa5\xbc\x45\xf9\x00\x01\\?\xd6', b'\x23\x00\x00\xf0\x63\xbc\x45\xf9\x00\x01\x3f\xd6'),
}  # fmt: skip

module = ExtractUtilsModule(
    'ims',
    'mediatek',
    device_rel_path='vendor/mediatek/ims',
    blob_fixups=blob_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
