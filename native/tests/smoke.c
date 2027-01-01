#include "visionxr_core.h"
#include <assert.h>

int main(void) {
    vxr_context *ctx = vxr_create();
    vxr_pose pose = {{1.0f, 2.0f, 3.0f}, {0.0f, 0.0f, 0.0f, 1.0f}, 1u};
    vxr_pose copy = {{0}, {0}, 0u};

    assert(vxr_abi_version() == VXR_CORE_ABI_VERSION);
    assert(ctx != 0);
    assert(vxr_is_running(ctx) == 0);
    assert(vxr_start(ctx) == 0);
    assert(vxr_is_running(ctx) == 1);
    assert(vxr_set_head_pose(ctx, &pose) == 0);
    assert(vxr_get_head_pose(ctx, &copy) == 0);
    assert(copy.position[1] == 2.0f);
    assert(vxr_set_button(ctx, 4u, 1u) == 0);
    assert(vxr_get_button(ctx, 4u) == 1);
    assert(vxr_set_button(ctx, 4u, 0u) == 0);
    assert(vxr_get_button(ctx, 4u) == 0);
    assert(vxr_stop(ctx) == 0);
    assert(vxr_is_running(ctx) == 0);
    vxr_destroy(ctx);
    return 0;
}
