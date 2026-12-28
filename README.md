# FPGA-Based LiDAR 3D Mapping System

A hardware-software integrated LiDAR-based 3D mapping system involving distance acquisition, pan-tilt scanning, coordinate transformation, and voxel-based 3D representation.

## Project Overview

This project focuses on developing a LiDAR-based 3D mapping system that captures distance measurements from the surrounding environment and processes them to generate a spatial representation of the scanned area.

The system integrates an ESP32-based acquisition setup, a pan-tilt mechanism for directional scanning, Python-based coordinate processing, and FPGA-related hardware integration.

The acquired distance measurements are converted into spatial coordinates, which are subsequently processed using voxel-based techniques to obtain a 3D representation of the scanned environment.

## System Architecture

The overall implementation consists of the following stages:

1. **Distance Acquisition:** LiDAR sensor measurements are acquired through the microcontroller-based interface.
2. **Pan-Tilt Scanning:** A servo-controlled mechanism provides directional movement to scan different regions of the environment.
3. **Data Processing:** Acquired measurements are transferred for further processing and coordinate generation.
4. **Coordinate Transformation:** Distance measurements and scanning information are used to calculate spatial coordinates.
5. **Voxel-Based Mapping:** Generated 3D coordinates are processed to identify occupied spatial regions and construct a 3D representation.
6. **Hardware Integration:** FPGA-related hardware resources and board configuration are included as part of the project development.

## Hardware Components

| Component | Purpose |
|---|---|
| LiDAR Sensor | Distance measurement |
| ESP32 | Sensor interfacing and data acquisition |
| Servo Motors | Pan-tilt scanning mechanism |
| Boolean FPGA Board | FPGA hardware platform |
| Supporting circuitry | Hardware interfacing and connections |

## Software and Development Tools

- **Arduino IDE:** ESP32 firmware development.
- **Python:** Coordinate processing and 3D mapping.
- **NumPy:** Numerical and coordinate operations.
- **3D Visualization:** Spatial representation of acquired measurements.
- **Xilinx Vivado:** FPGA-related development environment.

## Repository Structure

```text
fpga-lidar-mapping-system/
│
├── docs/
│   ├── project_notes.pdf
│   ├── voxelization_mechanism.docx
│   ├── pan_tilt_mechanism_reference.pdf
│   ├── project_presentation.pdf
│   ├── project_presentation.pptx
│   └── references.md
│
├── firmware/
│   ├── ESP_32.ino
│   ├── 10coordinates.py
│   ├── demo.py
│
│
├── hardware/
│   ├── boolean_board.xdc
│   ├── wiring_diagram.png
│   └── hardware_setup.png
│
├── images/
│   ├── system_architecture.png
│   ├── pan_tilt_mechanism.png
│   └── mapping_visualization.png
│
├── results/
│   ├── final_mapping_output.png
│   ├── point_cloud_output.png
│   └── coordinate_output.txt
│
├── video/
│   └── lidar_system_demo.mp4
│
└── README.md
```

*The structure above describes the intended organization; filenames should match the actual files committed to the repository.*

## Coordinate Processing and 3D Mapping

The coordinate processing stage converts acquired distance measurements into spatial points.

The general processing approach involves:

- Processing the acquired distance measurements.
- Associating measurements with scanning direction information.
- Converting measurements into spatial coordinates.
- Organizing generated points into a voxel-based representation.
- Sorting voxel indices and removing duplicate entries to identify unique occupied voxels.

This approach provides a structured representation of the scanned environment and forms the basis for 3D mapping.

## Project Results

The repository contains the following implementation evidence:

- ESP32 firmware and Python processing scripts.
- Hardware configuration and board constraint files.
- Coordinate-processing outputs.
- 3D mapping and voxelization visualizations.
- Hardware and system demonstration photographs.
- Complete project demonstration video.

### Demonstration

The project demonstration video is available in the [`video/`](video/) directory.

### Implementation Results

Refer to the [`results/`](results/) directory for the available mapping outputs, coordinate data and visualization evidence.

## References and Documentation

Supporting research papers, sensor datasheets, hardware documentation and mechanism references are maintained in the [`docs/`](docs/) directory.

Refer to [`docs/references.md`](docs/references.md) for the reference material used during project development.

## Project Scope and Limitations

This project involved the development and integration of hardware and software components for LiDAR-based spatial mapping.

The implementation should be understood in terms of its demonstrated sensor interfacing, scanning, coordinate processing and mapping capabilities.

FPGA-related hardware resources are documented in the repository. The inclusion of FPGA board constraints or reference material should not be interpreted as evidence of a completed RTL-to-GDSII implementation.

## Conclusion

The project demonstrates the integration of embedded hardware, sensor-based distance acquisition, coordinate processing and voxel-based 3D mapping to develop a LiDAR-based spatial scanning system.

It provided practical exposure to hardware-software interfacing, microcontroller programming, spatial data processing and system-level integration.

---

**Developed as an academic group project.**
