#ifndef VISIONXR_CORE_H
#define VISIONXR_CORE_H

#include <stdint.h>

#if defined(_WIN32)
  #if defined(VISIONXR_CORE_BUILD)
    #define VXR_API __declspec(dllexport)
  #else
    #define VXR_API __declspec(dllimport)
  #endif
#else
  #define VXR_API __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

#define VXR_CORE_ABI_VERSION 1u

typedef struct vxr_context vxr_context;

typedef struct vxr_pose {
    float position[3];
    float orientation_xyzw[4];
    uint8_t tracked;
} vxr_pose;

VXR_API uint32_t vxr_abi_version(void);
VXR_API vxr_context *vxr_create(void);
VXR_API void vxr_destroy(vxr_context *ctx);
VXR_API int32_t vxr_start(vxr_context *ctx);
VXR_API int32_t vxr_stop(vxr_context *ctx);
VXR_API int32_t vxr_is_running(const vxr_context *ctx);
VXR_API int32_t vxr_set_head_pose(vxr_context *ctx, const vxr_pose *pose);
VXR_API int32_t vxr_get_head_pose(const vxr_context *ctx, vxr_pose *out_pose);
VXR_API int32_t vxr_set_button(vxr_context *ctx, uint32_t button_id, uint8_t pressed);
VXR_API int32_t vxr_get_button(const vxr_context *ctx, uint32_t button_id);

#ifdef __cplusplus
}
#endif
#endif
