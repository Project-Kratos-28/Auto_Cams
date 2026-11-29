# Auto_Cams

Rover (Jetson Orin) side of the Kratos camera system. Submodule of
[`kratos-rover`](https://github.com/Project-Kratos-28/kratos-rover). The operator GUI that
views these streams is in [`Auto_Gui`](https://github.com/Project-Kratos-28/Auto_Gui).

| Folder | Runs on | What it is |
|---|---|---|
| `kratos_cameras/` | Orin | Finds the cameras and streams them to the GUI with GStreamer: H.265 RTP over UDP, or AV1 Matroska over TCP, per profile |
| `kratos_msgs/` | Orin + laptop | Camera stream list message and the start/stop services. The GUI builds against this copy |
| `orin_system_control/` | Orin (host) | `/kratos_system/*` services for the GUI's MAIN CONTROL tab. See its README |

## Camera profiles

`kratos_cameras/config/camera_profiles.yaml` holds one profile per camera type:

| Profile | Mode | Encoder |
|---|---|---|
| `normal` | 1280x720@30 MJPG | H.265 → UDP to `stream.destination_host` |
| `zed` | 2560x720@30 YUY2 (stereo side by side; the left eye is cropped out) | AV1 → TCP server |
| `gimbal` (OBSBOT Tiny 2 Lite) | 1920x1080@60 MJPG, software JPEG decode | AV1 → TCP server |

The GUI reads each stream's `encoder` from `/kratos/available_cameras` and picks the
matching receiver.

## Run

The Orin updater (`kratos-rover/scripts/orin/rover-update.sh`) builds `kratos_msgs` and
`kratos_cameras`. By hand:

```bash
ros2 launch kratos_cameras kratos_cameras.launch.py                     # IP from the YAML
ros2 launch kratos_cameras kratos_cameras.launch.py destination_host:=192.168.1.69
```

`destination_host` is the GUI laptop's IP. It only matters for the H.265 (UDP) profiles; the
AV1 ones listen on TCP and the GUI connects to them.
