"""Data hall coordinated 3D model generator for dc_model hall_seed000_d000.

Rebuilds the room background and routes three overhead MEP services:
- Telecom cable tray (CT-1)
- Power busway (BW-1)
- Chilled-water pipe (CHW-1)
from entries at X=0, Y=9900 clash-free, serving all rows and CRAH units.
"""
import sys
import os
import math
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.validate

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"


def build_model(out_path):
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    model = ifcopenshell.api.run("project.create_file", version="IFC4")

    # Project and Units
    project = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcProject", name="Meridian_Data_Center_Phase_1")
    ifcopenshell.api.run("unit.assign_unit", model, length={"is_metric": True, "raw": "MILLIMETRE"})

    # Modeling Contexts
    context = ifcopenshell.api.run("context.add_context", model, context_type="Model")
    body = ifcopenshell.api.run(
        "context.add_context", model,
        context_type="Model", context_identifier="Body", target_view="MODEL_VIEW", parent=context
    )

    # Spatial Structure
    site = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSite", name="Meridian_Site")
    building = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuilding", name="Meridian_Building")
    storey = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuildingStorey", name="Data_Hall_1")

    ifcopenshell.api.run("aggregate.assign_object", model, products=[site], relating_object=project)
    ifcopenshell.api.run("aggregate.assign_object", model, products=[building], relating_object=site)
    ifcopenshell.api.run("aggregate.assign_object", model, products=[storey], relating_object=building)

    # Helper: attach pset
    def add_pset(product, name, props):
        pset = ifcopenshell.api.run("pset.add_pset", model, product=product, name=name)
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=props)

    # Helper: create swept solid box representation
    # profile in local (X, Y) plane, extruded along local +Z by depth
    def create_box_rep(x_dim, y_dim, z_dim):
        profile = model.create_entity("IfcRectangleProfileDef", ProfileType="AREA", XDim=float(x_dim), YDim=float(y_dim))
        pos = model.create_entity("IfcAxis2Placement3D",
            Location=model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, 0.0)),
            Axis=model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0)),
            RefDirection=model.create_entity("IfcDirection", DirectionRatios=(1.0, 0.0, 0.0))
        )
        dir_z = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
        solid = model.create_entity("IfcExtrudedAreaSolid",
            SweptArea=profile,
            Position=pos,
            ExtrudedDirection=dir_z,
            Depth=float(z_dim)
        )
        rep = model.create_entity("IfcShapeRepresentation",
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid]
        )
        return model.create_entity("IfcProductDefinitionShape", Representations=[rep])

    # Helper: create swept solid cylinder representation
    def create_cyl_rep(radius, length):
        profile = model.create_entity("IfcCircleProfileDef", ProfileType="AREA", Radius=float(radius))
        pos = model.create_entity("IfcAxis2Placement3D",
            Location=model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, 0.0)),
            Axis=model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0)),
            RefDirection=model.create_entity("IfcDirection", DirectionRatios=(1.0, 0.0, 0.0))
        )
        dir_z = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
        solid = model.create_entity("IfcExtrudedAreaSolid",
            SweptArea=profile,
            Position=pos,
            ExtrudedDirection=dir_z,
            Depth=float(length)
        )
        rep = model.create_entity("IfcShapeRepresentation",
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid]
        )
        return model.create_entity("IfcProductDefinitionShape", Representations=[rep])

    # Helper: set placement matrix (translation in METRES per ifcopenshell API convention)
    def set_matrix_placement(product, mat):
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=product, matrix=mat)

    # -------------------------------------------------------------
    # 1. ACCESS FLOOR
    # -------------------------------------------------------------
    # A-301: 35 mm panel, top at 0.0, following room outline (27000 x 21000 mm)
    access_floor = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSlab", name="ACCESS-FLOOR", predefined_type="FLOOR")
    access_floor.ObjectType = "AccessFloor"
    ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[access_floor])
    access_floor.Representation = create_box_rep(27000.0, 21000.0, 35.0)

    # Center is at (13500, 10500), bottom at -35
    mat_af = np.eye(4)
    mat_af[0, 3] = 13.5
    mat_af[1, 3] = 10.5
    mat_af[2, 3] = -0.035
    set_matrix_placement(access_floor, mat_af)

    add_pset(access_floor, "Pset_DCM_AccessFloor", {
        "PanelThickness": 35.0,
        "TileSize": 600.0,
        "TopElevation": 0.0,
        "PlenumDepth": 865.0,
        "SlabElevation": -900.0,
    })

    # -------------------------------------------------------------
    # 2. STRUCTURAL COLUMNS
    # -------------------------------------------------------------
    # 6 columns, 600 x 600 mm, Z in [0, 3600]
    cols_data = [
        ("COL-A1", 8400.0, 8400.0),
        ("COL-B1", 16800.0, 8400.0),
        ("COL-C1", 25200.0, 8400.0),
        ("COL-A2", 8400.0, 16800.0),
        ("COL-B2", 16800.0, 16800.0),
        ("COL-C2", 25200.0, 16800.0),
    ]
    for ctag, cx, cy in cols_data:
        col = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcColumn", name=ctag, predefined_type="COLUMN")
        col.ObjectType = "StructuralColumn"
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[col])
        col.Representation = create_box_rep(600.0, 600.0, 3600.0)

        mat_c = np.eye(4)
        mat_c[0, 3] = cx / 1000.0
        mat_c[1, 3] = cy / 1000.0
        mat_c[2, 3] = 0.0
        set_matrix_placement(col, mat_c)

        add_pset(col, "Pset_DCM_Column", {
            "Tag": ctag,
            "Width": 600.0,
            "Depth": 600.0,
            "Height": 3600.0,
        })

    # -------------------------------------------------------------
    # 3. CABINET ROWS AND IN-ROW CRAH UNITS
    # -------------------------------------------------------------
    rows_sched = [
        ('A', 3000.0, 'SOUTH', ['4C1', 'CU', '3C1', 'N1', '3C1', 'CU'], ['6C1', 'SP', 'CU', '5C1']),
        ('B', 6000.0, 'NORTH', ['4C1', 'CU', '5C1', '2N1', 'CU'], ['7C1', 'SP', 'CU', '5C1']),
        ('C', 8400.0, 'SOUTH', ['3C1', 'CU', '6C1', '2-600', 'CU'], ['N1', '4C1', 'CU', 'SP', 'C1', '2-600', '3C1']),
        ('D', 11400.0, 'NORTH', ['4C1', 'CU', '3C1', '2N1', '2C1', 'CU'], ['7C1', 'SP', 'CU', '5C1']),
        ('E', 13800.0, 'SOUTH', ['4C1', 'CU', '5C1', 'N1', 'C1', 'CU'], ['6C1', 'SP', 'CU', '5C1']),
        ('F', 16800.0, 'NORTH', ['4C1', 'CU', '5C1', '2-600', 'CU'], ['2N1', '5C1', 'SP', '-600', 'CU', '4C1']),
    ]

    def parse_row_seq(seq):
        res = []
        for item in seq:
            if item.endswith('C1'):
                n = int(item[:-2]) if len(item) > 2 else 1
                for _ in range(n): res.append(('C1', 600.0, 1200.0))
            elif item.endswith('N1'):
                n = int(item[:-2]) if len(item) > 2 else 1
                for _ in range(n): res.append(('N1', 800.0, 1200.0))
            elif item == 'CU': res.append(('CU', 600.0, 1200.0))
            elif item == 'SP': res.append(('SP', 600.0, 1200.0))
            elif item == '2-600':
                res.append(('-600', 600.0, 1200.0))
                res.append(('-600', 600.0, 1200.0))
            elif item == '-600': res.append(('-600', 600.0, 1200.0))
        return res

    for r_name, r_y, r_facing, w_seq, e_seq in rows_sched:
        wp = parse_row_seq(w_seq)
        ep = parse_row_seq(e_seq)

        # Facing rotation:
        # Local profile: X is width, Y is depth (front face at local -Y).
        # SOUTH = -Y (rotation = 0 deg)
        # NORTH = +Y (rotation = 180 deg about Z)
        rot_mat = np.eye(4)
        if r_facing == 'NORTH':
            rot_mat[0, 0] = -1.0
            rot_mat[1, 1] = -1.0

        cur_x = 1800.0
        r_idx = 1
        cu_idx = 1

        for kind, w, d in wp:
            cx = cur_x + w / 2.0
            cy = r_y
            if kind in ('C1', 'N1'):
                tag = f"RACK-{r_name}{r_idx:02d}"
                rack = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFurniture", name=tag, predefined_type="USERDEFINED")
                rack.ObjectType = "Rack"
                ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[rack])
                rack.Representation = create_box_rep(w, d, 2000.0)

                m = rot_mat.copy()
                m[0, 3] = cx / 1000.0
                m[1, 3] = cy / 1000.0
                m[2, 3] = 0.0
                set_matrix_placement(rack, m)

                add_pset(rack, "Pset_DCM_Rack", {
                    "Tag": tag,
                    "Row": r_name,
                    "Type": kind,
                    "RU": 42,
                    "Height": 2000.0,
                    "Width": float(w),
                    "Depth": float(d),
                    "FrontFaces": r_facing,
                    "KwPerCab": 8.0,
                    "LoadKg": 1363.0,
                })
                r_idx += 1
            elif kind == 'CU':
                tag = f"CRAH-{r_name}{cu_idx:02d}"
                crah = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcUnitaryEquipment", name=tag, predefined_type="AIRHANDLER")
                crah.ObjectType = "CRAH"
                ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[crah])
                crah.Representation = create_box_rep(w, d, 2000.0)

                m = rot_mat.copy()
                m[0, 3] = cx / 1000.0
                m[1, 3] = cy / 1000.0
                m[2, 3] = 0.0
                set_matrix_placement(crah, m)

                add_pset(crah, "Pset_DCM_CRAH", {
                    "Tag": tag,
                    "Placement": "IN ROW",
                    "CapacityKw": 50.0,
                    "AirflowM3h": 9000.0,
                    "FrontFaces": r_facing,
                    "Service": "CHILLED WATER, DN50",
                    "Height": 2000.0,
                    "Width": float(w),
                    "Depth": float(d),
                })
                cu_idx += 1
            cur_x += w

        # Cross aisle break: east side starts at 11400.0
        cur_x = 11400.0
        for kind, w, d in ep:
            cx = cur_x + w / 2.0
            cy = r_y
            if kind in ('C1', 'N1'):
                tag = f"RACK-{r_name}{r_idx:02d}"
                rack = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFurniture", name=tag, predefined_type="USERDEFINED")
                rack.ObjectType = "Rack"
                ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[rack])
                rack.Representation = create_box_rep(w, d, 2000.0)

                m = rot_mat.copy()
                m[0, 3] = cx / 1000.0
                m[1, 3] = cy / 1000.0
                m[2, 3] = 0.0
                set_matrix_placement(rack, m)

                add_pset(rack, "Pset_DCM_Rack", {
                    "Tag": tag,
                    "Row": r_name,
                    "Type": kind,
                    "RU": 42,
                    "Height": 2000.0,
                    "Width": float(w),
                    "Depth": float(d),
                    "FrontFaces": r_facing,
                    "KwPerCab": 8.0,
                    "LoadKg": 1363.0,
                })
                r_idx += 1
            elif kind == 'CU':
                tag = f"CRAH-{r_name}{cu_idx:02d}"
                crah = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcUnitaryEquipment", name=tag, predefined_type="AIRHANDLER")
                crah.ObjectType = "CRAH"
                ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[crah])
                crah.Representation = create_box_rep(w, d, 2000.0)

                m = rot_mat.copy()
                m[0, 3] = cx / 1000.0
                m[1, 3] = cy / 1000.0
                m[2, 3] = 0.0
                set_matrix_placement(crah, m)

                add_pset(crah, "Pset_DCM_CRAH", {
                    "Tag": tag,
                    "Placement": "IN ROW",
                    "CapacityKw": 50.0,
                    "AirflowM3h": 9000.0,
                    "FrontFaces": r_facing,
                    "Service": "CHILLED WATER, DN50",
                    "Height": 2000.0,
                    "Width": float(w),
                    "Depth": float(d),
                })
                cu_idx += 1
            cur_x += w

    # -------------------------------------------------------------
    # 4. PERIMETER CRAH UNITS
    # -------------------------------------------------------------
    # A-601: CRAH-01..04, plan 1200 x 900, height 2000, front faces NORTH
    # Tiles: B01, P01, AC01, AQ01
    perim_crahs = [
        ("CRAH-01", 600.0, 0.0),
        ("CRAH-02", 9000.0, 0.0),
        ("CRAH-03", 16800.0, 0.0),
        ("CRAH-04", 25200.0, 0.0),
    ]
    for tag, px, py in perim_crahs:
        crah = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcUnitaryEquipment", name=tag, predefined_type="AIRHANDLER")
        crah.ObjectType = "CRAH"
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[crah])
        crah.Representation = create_box_rep(1200.0, 900.0, 2000.0)

        cx = px + 600.0
        cy = py + 450.0
        # Faces North (+Y): rotation = 180 deg if local front is -Y
        m = np.eye(4)
        m[0, 0] = -1.0
        m[1, 1] = -1.0
        m[0, 3] = cx / 1000.0
        m[1, 3] = cy / 1000.0
        m[2, 3] = 0.0
        set_matrix_placement(crah, m)

        add_pset(crah, "Pset_DCM_CRAH", {
            "Tag": tag,
            "Placement": "PERIMETER",
            "CapacityKw": 100.0,
            "AirflowM3h": 20000.0,
            "FrontFaces": "NORTH",
            "Service": "CHILLED WATER, DN100",
            "Height": 2000.0,
            "Width": 1200.0,
            "Depth": 900.0,
        })

    # -------------------------------------------------------------
    # 5. POWER DISTRIBUTION UNITS (PDUS)
    # -------------------------------------------------------------
    # Plan 762 x 813 mm, height 1959 mm
    pdus_data = [
        ("PDU-01", "A", 21000.0, 2400.0, "SOUTH"),
        ("PDU-02", "B", 21600.0, 5787.0, "NORTH"),
        ("PDU-03", "C", 21000.0, 7800.0, "SOUTH"),
        ("PDU-04", "D", 21600.0, 11187.0, "NORTH"),
        ("PDU-05", "E", 21000.0, 13200.0, "SOUTH"),
        ("PDU-06", "F", 21600.0, 16587.0, "NORTH"),
    ]
    for tag, serves, px, py, facing in pdus_data:
        pdu = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcElectricDistributionBoard", name=tag, predefined_type="DISTRIBUTIONBOARD")
        pdu.ObjectType = "PDU"
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[pdu])
        pdu.Representation = create_box_rep(762.0, 813.0, 1959.0)

        cx = px + 762.0 / 2.0
        cy = py + 813.0 / 2.0
        m = np.eye(4)
        if facing == "NORTH":
            m[0, 0] = -1.0
            m[1, 1] = -1.0
        m[0, 3] = cx / 1000.0
        m[1, 3] = cy / 1000.0
        m[2, 3] = 0.0
        set_matrix_placement(pdu, m)

        add_pset(pdu, "Pset_DCM_PDU", {
            "Tag": tag,
            "ServesRow": serves,
            "RatingKva": 225.0,
            "FrontFaces": facing,
            "WorkingSpaceMm": 900.0,
            "Height": 1959.0,
            "Width": 762.0,
            "Depth": 813.0,
        })

    # -------------------------------------------------------------
    # 6. COLD-AISLE CONTAINMENT (ROOFS AND DOORS)
    # -------------------------------------------------------------
    # CAC-BC: cold aisle Y in [6600, 7800], roof Y in [6500, 7900], width 1400, thk 55.5, Z in [2000, 2055.5]
    # CAC-DE: cold aisle Y in [12000, 13200], roof Y in [11900, 13300], width 1400, thk 55.5, Z in [2000, 2055.5]
    # 2 roof panels per aisle (west run x in [1800, 10000], east run x in [11400, 19800])
    containment_roofs = [
        ("CAC-BC-ROOF-WEST", "ROWS B / C", 1800.0, 10000.0, 7200.0),
        ("CAC-BC-ROOF-EAST", "ROWS B / C", 11400.0, 19800.0, 7200.0),
        ("CAC-DE-ROOF-WEST", "ROWS D / E", 1800.0, 10000.0, 12600.0),
        ("CAC-DE-ROOF-EAST", "ROWS D / E", 11400.0, 19800.0, 12600.0),
    ]
    for tag, contains, x0, x1, yc in containment_roofs:
        x_len = x1 - x0
        roof = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcCovering", name=tag, predefined_type="CEILING")
        roof.ObjectType = "ContainmentRoof"
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[roof])
        roof.Representation = create_box_rep(x_len, 1400.0, 55.5)

        m = np.eye(4)
        m[0, 3] = (x0 + x1) / 2000.0
        m[1, 3] = yc / 1000.0
        m[2, 3] = 2.0  # underside at 2000 mm
        set_matrix_placement(roof, m)

        add_pset(roof, "Pset_DCM_Containment", {
            "Tag": tag,
            "Contains": contains,
            "RoofWidth": 1400.0,
            "RoofThickness": 55.5,
            "RoofUnderside": 2000.0,
        })

    # End doors: 4 per aisle. Door size: 60 mm thick in X, 1200 mm wide in Y, 2055.5 mm high in Z
    containment_doors = [
        ("CAC-BC-DOOR-1", "ROWS B / C", 1770.0, 7200.0),
        ("CAC-BC-DOOR-2", "ROWS B / C", 10030.0, 7200.0),
        ("CAC-BC-DOOR-3", "ROWS B / C", 11370.0, 7200.0),
        ("CAC-BC-DOOR-4", "ROWS B / C", 19830.0, 7200.0),
        ("CAC-DE-DOOR-1", "ROWS D / E", 1770.0, 12600.0),
        ("CAC-DE-DOOR-2", "ROWS D / E", 10030.0, 12600.0),
        ("CAC-DE-DOOR-3", "ROWS D / E", 11370.0, 12600.0),
        ("CAC-DE-DOOR-4", "ROWS D / E", 19830.0, 12600.0),
    ]
    for tag, contains, cx, cy in containment_doors:
        door = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcDoor", name=tag, predefined_type="DOOR")
        door.ObjectType = "ContainmentDoor"
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[door])
        door.Representation = create_box_rep(60.0, 1200.0, 2055.5)

        m = np.eye(4)
        m[0, 3] = cx / 1000.0
        m[1, 3] = cy / 1000.0
        m[2, 3] = 0.0
        set_matrix_placement(door, m)

        add_pset(door, "Pset_DCM_Containment", {
            "Tag": tag,
            "Contains": contains,
            "DoorThickness": 60.0,
            "DoorHeight": 2055.5,
        })

    # -------------------------------------------------------------
    # 7. SPRINKLER HEADS
    # -------------------------------------------------------------
    # 63 Ceiling heads: grid X in [1500 + i*3000 for i in 0..8], Y in [1500 + j*3000 for j in 0..6]
    # Deflector at +3574.6 mm. Cylinder radius 25 mm from 3574.6 to 3600 mm (length 25.4 mm)
    grid_x = [1500.0 + i * 3000.0 for i in range(9)]
    grid_y = [1500.0 + j * 3000.0 for j in range(7)]

    spk_idx = 1
    for gy in grid_y:
        for gx in grid_x:
            tag = f"SPK-CEIL-{spk_idx:02d}"
            spk = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFireSuppressionTerminal", name=tag, predefined_type="SPRINKLER")
            spk.ObjectType = "SprinklerHead"
            ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[spk])
            spk.Representation = create_cyl_rep(25.0, 25.4)

            # Relocate heads interrupted by structure per F-101 Note 3 and Detail 2
            head_x = gx
            head_y = gy
            if abs(gx - 16500.0) < 1.0 and abs(gy - 16500.0) < 1.0:
                head_x = 16470.0
                head_y = 16470.0
            elif abs(gx - 25500.0) < 1.0 and abs(gy - 16500.0) < 1.0:
                head_x = 25530.0
                head_y = 16470.0

            m = np.eye(4)
            m[0, 3] = head_x / 1000.0
            m[1, 3] = head_y / 1000.0
            m[2, 3] = 3.5746  # base at deflector, extrudes up to soffit 3.6 m
            set_matrix_placement(spk, m)

            add_pset(spk, "Pset_DCM_Sprinkler", {
                "Tag": tag,
                "Type": "PENDENT",
                "DeflectorElevation": 3574.6,
                "Standoff": 460.0,
            })
            spk_idx += 1

    # 16 In-aisle heads: 8 in CAC-BC (Y=7200), 8 in CAC-DE (Y=12600)
    # Deflector at +1890 mm. Cylinder radius 25 mm from 1890 to 2000 mm (length 110 mm)
    in_aisle_x = [2300.0, 4760.0, 7230.0, 9700.0, 11890.0, 14360.0, 16820.0, 19290.0]
    aisle_ys = [7200.0, 12600.0]
    aisle_spk_idx = 1
    for ay in aisle_ys:
        for ax in in_aisle_x:
            tag = f"SPK-AISLE-{aisle_spk_idx:02d}"
            spk = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFireSuppressionTerminal", name=tag, predefined_type="SPRINKLER")
            spk.ObjectType = "SprinklerHead"
            ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[spk])
            spk.Representation = create_cyl_rep(25.0, 110.0)

            m = np.eye(4)
            m[0, 3] = ax / 1000.0
            m[1, 3] = ay / 1000.0
            m[2, 3] = 1.890  # base at deflector, extrudes up to roof underside at 2.0 m
            set_matrix_placement(spk, m)

            add_pset(spk, "Pset_DCM_Sprinkler", {
                "Tag": tag,
                "Type": "IN-AISLE",
                "DeflectorElevation": 1890.0,
                "Standoff": 460.0,
            })
            aisle_spk_idx += 1

    # -------------------------------------------------------------
    # 8. MEP ROUTING - THREE OVERHEAD SERVICES
    # -------------------------------------------------------------
    # Tier allocations (mutually disjoint Z bands):
    # Tier 1 (Telecom Cable Tray): Z in [2600, 2727] (Z_center = 2663.5)
    # Tier 2 (Power Busway):        Z in [2747, 2894] (Z_center = 2820.5)
    # Tier 3 (Chilled Water Pipe):  Z in [2914, 3082.3] (Z_center = 2998.15)

    # Segment creation helper for horizontal segments:
    # Runs along +X: profile width is YDim, height is ZDim, length is Depth along X
    def create_x_segment(ifc_class, name, pset_name, obj_type, x0, x1, yc, z_center, w_y, h_z, is_pipe=False, predefined_type=None, zone="OVERHEAD"):
        seg = ifcopenshell.api.run("root.create_entity", model, ifc_class=ifc_class, name=name, predefined_type=predefined_type)
        seg.ObjectType = obj_type
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[seg])
        length = float(x1 - x0)
        if is_pipe:
            seg.Representation = create_cyl_rep(w_y / 2.0, length)
        else:
            seg.Representation = create_box_rep(w_y, h_z, length)

        # Local Z along world +X:
        # matrix: world X = local Z, world Y = local X, world Z = local Y
        m = np.zeros((4, 4))
        m[0, 2] = 1.0
        m[1, 0] = 1.0
        m[2, 1] = 1.0
        m[3, 3] = 1.0
        m[0, 3] = x0 / 1000.0
        m[1, 3] = yc / 1000.0
        m[2, 3] = z_center / 1000.0
        set_matrix_placement(seg, m)

        add_pset(seg, pset_name, {
            "Tag": name,
            "Length": length,
            "Elevation": z_center,
            "Zone": zone,
        })
        return seg

    # Runs along +Y: profile width is XDim, height is ZDim, length is Depth along Y
    def create_y_segment(ifc_class, name, pset_name, obj_type, xc, y0, y1, z_center, w_x, h_z, is_pipe=False, predefined_type=None, zone="OVERHEAD"):
        seg = ifcopenshell.api.run("root.create_entity", model, ifc_class=ifc_class, name=name, predefined_type=predefined_type)
        seg.ObjectType = obj_type
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[seg])
        length = float(y1 - y0)
        if is_pipe:
            seg.Representation = create_cyl_rep(w_x / 2.0, length)
        else:
            seg.Representation = create_box_rep(w_x, h_z, length)

        # Local Z along world +Y:
        # matrix: world X = - local X, world Y = local Z, world Z = local Y
        m = np.zeros((4, 4))
        m[0, 0] = -1.0
        m[1, 2] = 1.0
        m[2, 1] = 1.0
        m[3, 3] = 1.0
        m[0, 3] = xc / 1000.0
        m[1, 3] = y0 / 1000.0
        m[2, 3] = z_center / 1000.0
        set_matrix_placement(seg, m)

        add_pset(seg, pset_name, {
            "Tag": name,
            "Length": length,
            "Elevation": z_center,
            "Zone": zone,
        })
        return seg

    # -------------------------------------------------------------
    # 8A. TELECOM CABLE TRAY (CT-1) - UNDER-FLOOR PLENUM
    # -------------------------------------------------------------
    # A-301 Note 3 & A-602: Permitted zone OVERHEAD OR PLENUM.
    # Placed in under-floor plenum: Z_center = -163.5 mm (top at -100 mm, bottom at -227 mm).
    # Keeps 65 mm clear below floor panel underside (ANSI/TIA-942 20 mm min).
    # Provides > 2800 mm vertical separation to busway (> 300 mm per E-101 Note 6).
    # Trunk at X = 500 (half-width = 341.5, X in [158.5, 841.5])
    # Entry at (0, 9900): connector from X = 0 to 158.5
    # Trunk from Y = 2650 to 16050
    # Branch headers at Y:
    # Row A: Y = 2650
    # Row B: Y = 5650
    # Row C: Y = 7650
    # Row D: Y = 11050
    # Row E: Y = 13450
    # Row F: Y = 16050

    def connect_elements(e1, e2):
        return model.create_entity(
            "IfcRelConnectsElements",
            GlobalId=ifcopenshell.guid.new(),
            RelatingElement=e1,
            RelatedElement=e2
        )

    ct_entry = create_x_segment(
        "IfcCableCarrierSegment", "CT-ENTRY", "Pset_DCM_CableTray", "CableTray",
        0.0, 158.5, 9900.0, -163.5, 683.0, 127.0, predefined_type="CABLETRAYSEGMENT", zone="PLENUM"
    )
    ct_trunk = create_y_segment(
        "IfcCableCarrierSegment", "CT-TRUNK", "Pset_DCM_CableTray", "CableTray",
        500.0, 2650.0, 16050.0, -163.5, 683.0, 127.0, predefined_type="CABLETRAYSEGMENT", zone="PLENUM"
    )
    connect_elements(ct_trunk, ct_entry)

    ct_rows = [
        ("A", 2650.0, 19200.0),
        ("B", 5650.0, 19800.0),
        ("C", 7650.0, 19200.0),
        ("D", 11050.0, 19800.0),
        ("E", 13450.0, 19200.0),
        ("F", 16050.0, 19800.0),
    ]
    for r_name, r_y, r_end_x in ct_rows:
        seg = create_x_segment(
            "IfcCableCarrierSegment", f"CT-ROW-{r_name}", "Pset_DCM_CableTray", "CableTray",
            841.5, r_end_x, r_y, -163.5, 683.0, 127.0, predefined_type="CABLETRAYSEGMENT", zone="PLENUM"
        )
        connect_elements(ct_trunk, seg)

    # -------------------------------------------------------------
    # 8B. POWER BUSWAY (BW-1)
    # -------------------------------------------------------------
    # Size: 128 W x 147 H. Z in [2747, 2894], Z_center = 2820.5
    # Trunk at X = 1100 (half-width = 64, X in [1036, 1164])
    # Entry at (0, 9900): connector from X = 0 to 1036
    # Trunk from Y = 3450 to 17300
    # Branch headers at Y:
    # Row A: Y = 3450
    # Row B: Y = 6450
    # Row C: Y = 8900 (clears column at Y in [8100, 8700])
    # Row D: Y = 11850
    # Row E: Y = 14250
    # Row F: Y = 17300 (clears column at Y in [16500, 17100])

    bw_entry = create_x_segment(
        "IfcCableSegment", "BW-ENTRY", "Pset_DCM_Busway", "Busway",
        0.0, 1036.0, 9900.0, 2820.5, 128.0, 147.0, predefined_type="BUSBARSEGMENT"
    )
    bw_trunk = create_y_segment(
        "IfcCableSegment", "BW-TRUNK", "Pset_DCM_Busway", "Busway",
        1100.0, 3450.0, 17300.0, 2820.5, 128.0, 147.0, predefined_type="BUSBARSEGMENT"
    )
    connect_elements(bw_trunk, bw_entry)

    bw_rows = [
        ("A", 3450.0, 19200.0),
        ("B", 6450.0, 19800.0),
        ("C", 8900.0, 19200.0),
        ("D", 11850.0, 19800.0),
        ("E", 14250.0, 19200.0),
        ("F", 17300.0, 19800.0),
    ]
    for r_name, r_y, r_end_x in bw_rows:
        seg = create_x_segment(
            "IfcCableSegment", f"BW-ROW-{r_name}", "Pset_DCM_Busway", "Busway",
            1164.0, r_end_x, r_y, 2820.5, 128.0, 147.0, predefined_type="BUSBARSEGMENT"
        )
        connect_elements(bw_trunk, seg)

    # -------------------------------------------------------------
    # 8C. CHILLED WATER PIPE (CHW-1)
    # -------------------------------------------------------------
    # Size: OD 168.3 (radius 84.15). Z in [2914, 3082.3], Z_center = 2998.15
    # Trunk at X = 1600 (radius = 84.15, X in [1515.85, 1684.15])
    # Entry at (0, 9900): connector from X = 0 to 1515.85
    # Trunk from Y = 1200 to 17480
    # Branch headers at Y:
    # Perimeter gallery: Y = 1200, from X = 1684.15 to 25800 (serving CRAH-01..04)
    # Row A: Y = 3200
    # Row B: Y = 6200
    # Row C: Y = 9080 (clears column at Y in [8100, 8700])
    # Row D: Y = 11600
    # Row E: Y = 14000
    # Row F: Y = 17480 (clears column at Y in [16500, 17100])

    chw_entry = create_x_segment(
        "IfcPipeSegment", "CHW-ENTRY", "Pset_DCM_Pipe", "ChilledWaterPipe",
        0.0, 1515.85, 9900.0, 2998.15, 168.3, 168.3, is_pipe=True, predefined_type="RIGIDSEGMENT"
    )
    chw_trunk = create_y_segment(
        "IfcPipeSegment", "CHW-TRUNK", "Pset_DCM_Pipe", "ChilledWaterPipe",
        1600.0, 1200.0, 17480.0, 2998.15, 168.3, 168.3, is_pipe=True, predefined_type="RIGIDSEGMENT"
    )
    connect_elements(chw_trunk, chw_entry)

    chw_branches = [
        ("PERIMETER", 1200.0, 25800.0),
        ("ROW-A", 3200.0, 19200.0),
        ("ROW-B", 6200.0, 19800.0),
        ("ROW-C", 9080.0, 19200.0),
        ("ROW-D", 11600.0, 19800.0),
        ("ROW-E", 14000.0, 19200.0),
        ("ROW-F", 17480.0, 19800.0),
    ]
    for b_name, b_y, b_end_x in chw_branches:
        seg = create_x_segment(
            "IfcPipeSegment", f"CHW-{b_name}", "Pset_DCM_Pipe", "ChilledWaterPipe",
            1684.15, b_end_x, b_y, 2998.15, 168.3, 168.3, is_pipe=True, predefined_type="RIGIDSEGMENT"
        )
        connect_elements(chw_trunk, seg)

    # -------------------------------------------------------------
    # 9. VALIDATION AND FILE WRITE
    # -------------------------------------------------------------
    logger = ifcopenshell.validate.json_logger()
    ifcopenshell.validate.validate(model, logger, express_rules=True)
    if logger.statements:
        print(f"Validation warnings/errors ({len(logger.statements)}):")
        for stmt in logger.statements[:10]:
            print(stmt)

    model.write(out_path)
    print(f"Successfully generated coordinated IFC4 model at: {out_path}")


if __name__ == "__main__":
    build_model(OUT_PATH)
