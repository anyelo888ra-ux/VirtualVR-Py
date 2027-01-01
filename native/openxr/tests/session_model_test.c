#include "visionxr_session.h"
#include <assert.h>

int main(void) {
    vxr_session_model *s = vxr_session_model_create();
    assert(s != 0);
    assert(vxr_session_model_state(s) == VXR_SESSION_IDLE);
    assert(vxr_session_model_begin(s) == -1);
    assert(vxr_session_model_prepare(s) == 0);
    assert(vxr_session_model_state(s) == VXR_SESSION_READY);
    assert(vxr_session_model_begin(s) == 0);
    assert(vxr_session_model_wait_frame(s) == 0);
    assert(vxr_session_model_wait_frame(s) == -1);
    assert(vxr_session_model_end_frame(s) == -1);
    assert(vxr_session_model_begin_frame(s) == 0);
    assert(vxr_session_model_end_frame(s) == 0);
    assert(vxr_session_model_frame_count(s) == 1u);
    assert(vxr_session_model_request_stop(s) == 0);
    assert(vxr_session_model_state(s) == VXR_SESSION_STOPPING);
    assert(vxr_session_model_end(s) == 0);
    assert(vxr_session_model_state(s) == VXR_SESSION_EXITED);
    vxr_session_model_destroy(s);
    return 0;
}
