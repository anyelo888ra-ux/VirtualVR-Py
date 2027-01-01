#ifndef VISIONXR_SESSION_H
#define VISIONXR_SESSION_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif

typedef struct vxr_session_model vxr_session_model;
typedef enum vxr_session_state {
    VXR_SESSION_IDLE = 0,
    VXR_SESSION_READY = 1,
    VXR_SESSION_RUNNING = 2,
    VXR_SESSION_STOPPING = 3,
    VXR_SESSION_EXITED = 4
} vxr_session_state;

vxr_session_model *vxr_session_model_create(void);
void vxr_session_model_destroy(vxr_session_model *session);
int32_t vxr_session_model_prepare(vxr_session_model *session);
int32_t vxr_session_model_begin(vxr_session_model *session);
int32_t vxr_session_model_request_stop(vxr_session_model *session);
int32_t vxr_session_model_end(vxr_session_model *session);
int32_t vxr_session_model_state(const vxr_session_model *session);
int32_t vxr_session_model_wait_frame(vxr_session_model *session);
int32_t vxr_session_model_begin_frame(vxr_session_model *session);
int32_t vxr_session_model_end_frame(vxr_session_model *session);
uint64_t vxr_session_model_frame_count(const vxr_session_model *session);

#ifdef __cplusplus
}
#endif
#endif
