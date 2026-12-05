import ifcopenshell


ifc_file = ifcopenshell.open("AC20-FZK-Haus.ifc")


print("IFC file loaded:", ifc_file.schema)

projects = ifc_file.by_type("IfcProject")
for project in projects:
    print("Project Name:", project.Name)



stairs = ifc_file.by_type("IfcStair")
print("\nNumber of stairs:", len(stairs))
for stair in stairs:
    print(stair.GlobalId, stair.Name)


slabs = ifc_file.by_type("IfcSlab")
print("\nNumber of slabs:", len(slabs))


for i, slab in enumerate(slabs, 1):
    slab.Name = f"Renamed_Slab_{i}"
    print(f"Updated slab: {slab.GlobalId} -> {slab.Name}")



print("\nSpatial Structure:")
project = ifc_file.by_type("IfcProject")[0]
for site in project.IsDecomposedBy[0].RelatedObjects:
    for building in site.IsDecomposedBy[0].RelatedObjects:
        for storey in building.IsDecomposedBy[0].RelatedObjects:
            print("Storey", storey.Name, "Elevation", storey.Elevation)


types = set(el.is_a() for el in ifc_file)
print("\nObject types in file:", types)


ifc_file.write("AC20-FZK-Haus_renamed.ifc")

