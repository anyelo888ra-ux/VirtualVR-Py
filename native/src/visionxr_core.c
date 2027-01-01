#define VISIONXR_CORE_BUILD
#include "visionxr_core.h"
#include <stdlib.h>
#include <string.h>

#define VXR_MAX_BUTTONS 64u

struct vxr_context {
    uint8_t running;
    vxr_pose head_pose;
    uint64_t buttons;
};

uint32_t vxr_abi_version(void) { return VXR_CORE_ABI_VERSION; }

vxr_context *vxr_create(void) {
    vxr_context *ctx = (vxr_context *)calloc(1u, sizeof(vxr_context));
    if (ctx) {
        ctx->head_pose.orientation_xyzw[3] = 1.0f;
    }
    return ctx;
}

void vxr_destroy(vxr_context *ctx) { free(ctx); }

int32_t vxr_start(vxr_context *ctx) {
    if (!ctx) return -1;
    ctx->running = 1u;
    return 0;
}

int32_t vxr_stop(vxr_context *ctx) {
    if (!ctx) return -1;
    ctx->running = 0u;
    return 0;
}

int32_t vxr_is_running(const vxr_context *ctx) {
    return ctx ? (int32_t)ctx->running : -1;
}

int32_t vxr_set_head_pose(vxr_context *ctx, const vxr_pose *pose) {
    if (!ctx || !pose) return -1;
    ctx->head_pose = *pose;
    return 0;
}

int32_t vxr_get_head_pose(const vxr_context *ctx, vxr_pose *out_pose) {
    if (!ctx || !out_pose) return -1;
    *out_pose = ctx->head_pose;
    return 0;
}

int32_t vxr_set_button(vxr_context *ctx, uint32_t button_id, uint8_t pressed) {
    if (!ctx || button_id >= VXR_MAX_BUTTONS || pressed > 1u) return -1;
    if (pressed) ctx->buttons |= (UINT64_C(1) << button_id);
    else ctx->buttons &= ~(UINT64_C(1) << button_id);
    return 0;
}

int32_t vxr_get_button(const vxr_context *ctx, uint32_t button_id) {
    if (!ctx || button_id >= VXR_MAX_BUTTONS) return -1;
    return (ctx->buttons & (UINT64_C(1) << button_id)) ? 1 : 0;
}
