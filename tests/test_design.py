"""Check the assumptions and calculations in the worked design problems."""
from itertools import product
from math import sin,pi
import re
import zipfile

from course import ROOT, lines
from guided import records
from opening import folio
from study import problems, subject_terms, PROBLEM_LABS, REVIEW_LABS


def values(n):
    return [x["summary"] for x in records(n)]


def rows(n,x):
    return records(n)[x]["rows"]


def test_problems_and_links():
    md=lines("textbook/book.md")
    web=lines("textbook/book.html")
    with zipfile.ZipFile(ROOT/"textbook/book.epub") as f:
        epub=f.read("book.xhtml").decode()
    titles=problems()
    assert len(titles)==30 and len({v[0] for v in titles.values()})==30
    assert web.count('<details class="worked">')==web.count('Records for this problem')==30
    assert epub.count("Records for this problem")==30 and "<details" not in epub
    for key,(title,*parts) in titles.items():
        assert title in md and "## Worked solution" in parts
        body=md.split("## "+title+"\n",1)[1].split('<a id="s',1)[0]
        group=REVIEW_LABS[int(key[1:])-1] if key[0]=="R" else PROBLEM_LABS[int(key)-1]
        assert [int(n) for n in re.findall(r'\[Lab (\d+)\.',body)]==list(group)
    for doc in (md,web,epub,lines("index.html"),lines("README.md")):
        assert not re.search(r"teaching\s+edition\s+\d+\.\d+\.\d+",doc,re.I)


def test_directory_targets():
    pages=re.split(r'<a id="s\d+"></a>',lines("textbook/book.md"))[1:]
    starts={int(n):pos for pos,page in enumerate(pages,1)
            for n in re.findall(r'id="lesson-(\d+)"',page)}
    assert set(starts)==set(range(1,61))
    def entries(prefix):
        return [(label,int(num),page) for block in pages if block.strip().startswith("# "+prefix)
                for label,num,page in re.findall(r'^\[(.*?)\]\(#s(\d+)\)    (\d+)$',block,re.M)]
    labs=entries('Laboratory directory')
    subjects=entries('Subject index')
    assert len(labs)==60 and len(subjects)==120
    assert [n for _,n,_ in labs]==list(starts.values())
    expected=sorted([(term,starts[i]+j) for i,pair in enumerate(subject_terms(),1)
                     for j,term in enumerate(pair)],key=lambda item:item[0].casefold())
    assert [(label,n) for label,n,_ in subjects]==expected
    assert all(folio(n)==page for _,n,page in subjects+labs)


def test_permissions_from_observations():
    candidates=[mask for mask in range(8) if [rows(1,mask)[i][5] for i in (3,7,1)]==[1,1,0]]
    assert candidates==[2,3]
    assert [rows(1,m)[2][5] for m in candidates]==[1,0]
    assert [rows(1,7)[i][5] for i in (2,3,7)]==[0,0,1]
    assert [r[0] for r in rows(2,1) if r[-1]]==list(range(2,10))


def test_counter_and_queue():
    assert [i for i in range(12) if (6+i)%8==1]==[3,11]
    assert rows(5,6)[3][1:3]==[1,7]
    for service_first,peak in [(False,3),(True,2)]:
        waiting=maximum=0
        for tick in range(9):
            if service_first and tick>=6:
                waiting=max(0,waiting-1)
            waiting+=int(tick in (1,3,6))
            maximum=max(waiting,maximum)
            if not service_first and tick>=6:
                waiting=max(0,waiting-1)
        assert maximum==peak and waiting==0
    assert [sum(r[k] for r in rows(8,6)) for k in (1,3,5)]==[3,1,2]


def test_register_and_poll():
    change=lambda byte:byte&0xf8|3
    set_bit=lambda byte:byte|64
    assert change(0xb4)==values(10)[3]==0xb3
    assert set_bit(0xb4)==0xf4
    assert set_bit(change(0xb4))==change(set_bit(0xb4))==0xf3
    assert values(11)==[0,2,1,0,2,1,0,2]
    assert not any(i==1 for i in range(0,10,3))


def test_storage_budget_and_offsets():
    assert [r[2] for r in rows(15,4)]==[6]*4
    assert [len(range(i,24,5)) for i in range(5)]==[5,5,5,5,4]
    img=ROOT/"firmware"
    assert rows(16,1)[-1][1:]==[65652,116,8]
    flat=(img/"logger2.bin").read_bytes()
    assert flat[116:124]==b"COLD/07\0"
    assert (img/"logger2.elf").read_bytes()[65656]==flat[120]==0x2f
    assert rows(26,6)[0][1:]==[116,7]


def test_frame_budget_and_wire():
    assert 9600*0.025==240 and 264/9600*1000==27.5
    assert divmod(240,11)==(21,9) and 9/9600*1000==0.9375 and 264/.025==10560
    assert [r[1] for r in rows(19,2)[1:-1]]==[1,1,0,0,0,0,1,0]
    assert [round(size*10/9.6,3) for size in (7,8)]==[7.292,8.333]
    assert values(20)[1:3]==[1,0]
    assert [r[2] for r in rows(22,2) if r[3]]==[1,0,0,1,0,1,0,0,0]
    assert next(r for r in rows(23,3) if not r[-1])==[5,0,1,0,1,0]
    assert values(23)[4]==2


def test_scan_and_size():
    state=6
    rotation=[]
    for _ in range(4):
        state=state//2+(state%2)*8
        rotation.append(state)
    assert rotation==[3,9,12,6]
    assert [r[3] for r in rows(25,6)]==[5,10,13,6]
    assert [r[2] for r in rows(25,6)]==[1,1,0,1]
    for i,expected in enumerate(((22,70,108),(14,94,124))):
        function=sum(r[1] for r in rows(27,i))
        total=(ROOT/f"firmware/logger{2*i}.bin").stat().st_size
        assert (function,values(16)[i]-function,total)==expected
        assert total==sum(r[-1] for r in rows(16,i))


def test_capacity_and_page_isolation():
    assert rows(29,6)[-1]==[6,256,0,1]
    assert all(r[3]==0 for r in rows(28,4))
    assert [r[0] for r in rows(31,5) if r[1] and not r[2]]==[8,9,10,11]
    assert all(len({r[1] for r in rows(31,x)[8:]})==1 for x in range(8))
    assert [r[3] for r in rows(32,2)]==[8]*4


def test_acceptance_and_confirmation():
    assert all([r[-1] for r in rows(34,x)]==[1]+[0]*8 for x in range(8))
    assert rows(36,4)[3]==[3,1,0]
    assert rows(37,4)[4:7]==[[4,1,1,0,0,3],[5,1,1,1,0,3],[6,1,1,1,1,4]]
    assert values(37)==[3]*6+[4,4]


def test_sampling_and_intervals():
    assert all(a==b for _,a,b in rows(38,1))
    assert [r[1] for r in rows(38,1)[:4]]==[0,1,0,-1]
    assert [round(sin(2*pi*f/16),3) for f in (2,10)]==[.707,-.707]
    for k in (0,4):
        record=records(41)[k]
        low,high=record["details"]["approx_95_normal"]
        assert round(high-low,5)==.90545
        assert (low,high)==[(-.51774,.38771),(.48226,1.38771)][k//4]
    assert all(round(q[2]-p[2],6)==p[1] for p,q in zip(rows(41,0),rows(41,4)))
    assert [values(42)[i] for i in (3,5)]==[4,0]


def test_paired_timing_and_filter():
    r=rows(44,4)
    assert {v[1] for v in r}&{v[2] for v in r}=={12,13,14}
    assert {v[2]-v[1] for v in r}=={6}
    for x in (0,3,7):
        a=rows(46,x)
        assert [i for i,_,v in a if v]==list(range(8,9+x))
        assert sum(v for _,_,v in a)==8 and max(v for _,_,v in a)==8/(x+1)
    assert sum(v for _,_,v in rows(46,3)[:10])==4


def test_missing_inputs_and_pulses():
    assert values(48)[4]==0
    assert [255-(1<<n) for n in range(8)][4]==239
    for fault in range(8):
        probes=[1<<i for i in range(8)]
        assert [i for i,x in enumerate(probes) if (x & ~(1<<fault))!=x]==[fault]
    for x,edges in [(5,[1,8]),(6,[1])]:
        assert [t for t,_,pulse in rows(50,x) if pulse]==edges


def test_voter_and_service():
    for intended in (0,1):
        voter=[rows(54,x)[intended] for x in range(1,8)]
        assert sum(r[-1] for r in voter)==6
        assert sum(r[-2]!=intended for r in voter)==4
        assert sum(r[-2]!=intended and r[-1] for r in voter)==3
    histories=list(product((0,1),repeat=3))
    assert len([h for h in histories if any(h)])==7
    assert len([h for h in histories if h[2]])==4
    assert rows(56,2)[-1]==[3,8,1,0]


def test_coverage_and_disposition():
    assert values(57)[6]==87.5
    for x in (3,5,6):
        assert [r[0] for r in rows(58,x) if r[-1]]==[x]
    assert [r[0] for r in rows(58,7) if r[1]]==[7]
    assert [r[0] for r in rows(59,0) if r[-1]]==list(range(3,8))
    assert all(r[3]==r[-1]==0 for r in rows(59,2))
    assert abs(values(41)[6])>3
    assert [r[0] for r in rows(60,2) if r[-1]]==[4]
