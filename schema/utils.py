from pxr import G4

def add_listeners(stage) :
    for x in stage.Traverse() :
        print("add_listener>", x.GetTypeName(), x.GetName())
        if x.GetTypeName() == "MultiUnion" :
            G4.MultiUnion(x).InstallUpdateListener()
        elif x.GetTypeName() == "DisplacedSolid" :
            G4.DisplacedSolid(x).InstallUpdateListener()
        elif x.GetTypeName() == "Box" :
            G4.Box(x).InstallUpdateListener()
        elif x.GetTypeName() == "Tubs" :
            G4.Tubs(x).InstallUpdateListener()
        elif x.GetTypeName() == "Cons" :
            G4.Cons(x).InstallUpdateListener()
        elif x.GetTypeName() == "Orb" :
            G4.Orb(x).InstallUpdateListener()
        elif x.GetTypeName() == "Union"  :
            G4.Union(x).InstallUpdateListener()
        elif x.GetTypeName() == "Subtraction" :
            G4.Subtraction(x).InstallUpdateListener()
        elif x.GetTypeName() == "Intersection" :
            G4.Intersection(x).InstallUpdateListener()
        elif x.GetTypeName() == "Placement" :
            G4.Placement(x).InstallUpdateListener()
        else :
            print("add_listener> not found", x.GetTypeName(), x.GetName())


