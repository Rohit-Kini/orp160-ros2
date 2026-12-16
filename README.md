# orp160-ros2

Unofficial community model of the 160 mm [OpenRoboticPlatform](https://openroboticplatform.com/) chassis by Nikodem Bartnik, who ran the [original Kickstarter campaign](https://www.kickstarter.com/projects/nikodembartnik/the-first-openroboticplatform-chassis-make-100). This project is not affiliated with or endorsed by Nikodem Bartnik or OpenRoboticPlatform.

![The assembled chassis: two yellow plates above a black base plate with two wheels](docs/orp_chassis.png)

The goal is a ROS 2 robot you can simulate. So far the repository holds the CAD model and a mesh; the ROS 2 packages are still to come (see the [roadmap](#roadmap)).

## Views

| Side | Front |
| --- | --- |
| ![Side view](docs/orp_chassis_side.png) | ![Front view, showing both motors and their brackets](docs/orp_chassis_front.png) |
| **Underside** (bottom plate drawn see-through) | **Exploded** |
| ![Underside view, showing both motors, both wheels and both casters](docs/orp_chassis_underside.png) | ![Exploded view of plates, posts, motors, brackets, wheels and casters](docs/orp_chassis_exploded.png) |

## Specs

| Part | Model |
| --- | --- |
| Plates | 3 × Ø160 mm, 2.5 mm thick, 60 mm apart |
| Hole grid | 20 mm spacing, Ø3.5 mm holes |
| Drive | 2 × TT motors, one per side |
| Wheels | 2 × Ø65 mm, 12 mm wide, 114 mm between wheel centres |
| Casters | 2, front and back, modelled as simple cones |
| Overall height | 146.25 mm, from the ground to the top plate |

These are the dimensions of this CAD model. They have not yet been checked against a real kit.

## Repository layout

```text
docs/             renders used in this README
hardware/cad/     SolidCraft source (.sc), STEP export and the script that generates the build steps
hardware/meshes/  STL mesh of the whole chassis
ros2/             ROS 2 packages (empty for now)
```

## Credits

- **Nikodem Bartnik** designed the 160 mm chassis this model is based on.
- **Nikodem Bartnik and the OpenRoboticPlatform community** developed the ORP standard, including the [design rules](https://openroboticplatform.com/designrules) and the 20 mm hole grid.

The CAD here is a fresh model drawn from scratch and does not contain the original design files. See [NOTICE](NOTICE) for the full credits and [CITATION.cff](CITATION.cff) to cite this work.

## Roadmap

- **v0.1:** Gazebo simulation
- **v0.2:** Nav2 navigation
- **v0.3:** Isaac Sim

## Licence

[MIT](LICENSE)
