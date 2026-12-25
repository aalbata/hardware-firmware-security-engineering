"""Aligned pairs of observations for the comparative reading exercise."""
from guided import records
from course import ROOT, LABS, svg

PAIRS = {
 61:(1,"accepted","Identify an excess grant",
     "Follow case 3 vertically across the two settings. The upper trace rises to 1 and the lower remains at 0. Case 7 stays high in both traces. Adding the service check removed exactly one unauthorized decision and preserved the authorized request."),
 62:(8,"merged","Locate the lost events",
     "At ticks 3 and 6 the lower trace rises to 1. In both rows the pending flag was already set when another event arrived. The upper trace shows no merge. A later service cannot reconstruct the number of events from that single flag."),
 63:(50,"pulse","Identify a missing edge",
     "The pulse at edge 1 survives in both traces. The later pulse at edge 8 disappears when the initial high interval extends through edge 7. There is no low sample between the two requests."),
 64:(55,"publish","Test both sides of an interlock",
     "Read cases 3 and 7 together. The lower trace stays high at case 3 and falls to 0 at case 7. A permanently disconnected output would also prevent publication during reset, but it would fail case 3.")
}


def paired(n):
    lab,field,_,_=PAIRS[n]
    a,b=LABS[lab]["pair"]
    data=records(lab)
    u,v=data[a],data[b]
    k=u["columns"].index(field)
    assert v["columns"]==u["columns"]
    assert [r[0] for r in u["rows"]]==[r[0] for r in v["rows"]]
    rows=[[r[0],r[k],s[k]] for r,s in zip(u["rows"],v["rows"])]
    assert all(set(row[1:])<={0,1} for row in rows)
    return dict(u,columns=[u["columns"][0],f"{field} at x = {a}",f"{field} at x = {b}"],rows=rows),v


def write_pairs():
    for n in PAIRS:
        u,v=paired(n)
        (ROOT/f"figures/{n}.svg").write_bytes((svg(u,comparison=v)+"\n").encode())


def exercise(add):
    for i,title in [(61,"Compare the same row across settings"),(63,"Read a pulse and a permission")]:
        parts=[]
        for n in (i,i+1):
            lab,field,objective,comment=PAIRS[n]
            a,b=LABS[lab]["pair"]
            parts.extend(["## "+objective,
                f"Use Figure {n} to compare the {field} column in Lab {lab:02}. The heading gives the whole-run results.",
                n,f"~ Figure {n}. Lab {lab:02}. The upper strip shows x = {a} and the lower strip shows x = {b}.",comment])
        add("Comparative reading",title,*parts)
