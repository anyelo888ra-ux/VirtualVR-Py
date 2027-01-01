#include "visionxr_session.h"
#include <stdlib.h>

struct vxr_session_model {
    vxr_session_state state;
    uint64_t frame_count;
    uint8_t frame_waited;
    uint8_t frame_begun;
};

vxr_session_model *vxr_session_model_create(void) {
    return (vxr_session_model *)calloc(1u, sizeof(vxr_session_model));
}
void vxr_session_model_destroy(vxr_session_model *session) { free(session); }

int32_t vxr_session_model_prepare(vxr_session_model *session) {
    if (!session || session->state != VXR_SESSION_IDLE) return -1;
    session->state = VXR_SESSION_READY;
    return 0;
}
int32_t vxr_session_model_begin(vxr_session_model *session) {
    if (!session || session->state != VXR_SESSION_READY) return -1;
    session->state = VXR_SESSION_RUNNING;
    return 0;
}
int32_t vxr_session_model_request_stop(vxr_session_model *session) {
    if (!session || session->state != VXR_SESSION_RUNNING) return -1;
    session->state = VXR_SESSION_STOPPING;
    session->frame_waited = 0u;
    session->frame_begun = 0u;
    return 0;
}
int32_t vxr_session_model_end(vxr_session_model *session) {
    if (!session || (session->state != VXR_SESSION_STOPPING &&
                     session->state != VXR_SESSION_RUNNING)) return -1;
    session->state = VXR_SESSION_EXITED;
    session->frame_waited = 0u;
    session->frame_begun = 0u;
    return 0;
}
int32_t vxr_session_model_state(const vxr_session_model *session) {
    return session ? (int32_t)session->state : -1;
}
int32_t vxr_session_model_wait_frame(vxr_session_model *session) {
    if (!session || session->state != VXR_SESSION_RUNNING ||
        session->frame_waited || session->frame_begun) return -1;
    session->frame_waited = 1u;
    return 0;
}
int32_t vxr_session_model_begin_frame(vxr_session_model *session) {
    if (!session || session->state != VXR_SESSION_RUNNING ||
        !session->frame_waited || session->frame_begun) return -1;
    session->frame_begun = 1u;
    return 0;
}
int32_t vxr_session_model_end_frame(vxr_session_model *session) {
    if (!session || session->state != VXR_SESSION_RUNNING ||
        !session->frame_waited || !session->frame_begun) return -1;
    session->frame_waited = 0u;
    session->frame_begun = 0u;
    session->frame_count++;
    return 0;
}
uint64_t vxr_session_model_frame_count(const vxr_session_model *session) {
    return session ? session->frame_count : 0u;
}
