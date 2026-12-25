"""Executable models for a fictional cold-chain logger. All inputs are public."""
from itertools import product
from statistics import mean, variance
from math import sqrt, pi, sin, log10
from random import Random
from pathlib import Path
from hashlib import sha256
import struct
import zlib


def trace(columns, rows, summary, **details):
    rows = [list(r) for r in rows]
    assert rows and all(len(row) == len(columns.split('|')) for row in rows)
    return dict(columns=columns.split('|'), rows=rows, summary=summary, details=details)


def lab01(x):
    """Read, validate and commit are separate decisions. A missing guard is always true."""
    rows = []
    for service, valid, idle in product(range(2), repeat=3):
        required = service and valid and idle
        allowed = (service or not x & 4) and (valid or not x & 2) and (idle or not x & 1)
        rows.append([4*service+2*valid+idle, service, valid, idle, required, int(allowed), int(allowed != required)])
    return trace("case|service|valid|idle|required|accepted|unsafe writes", rows,
                 sum(r[-1] for r in rows), guards=f"{x:03b}", threshold_before=8,
                 threshold_after_case_3=4 if rows[3][-2] else 8)



def lab02(x):
    """Reset clears a service permit. Compare sticky and cleared state."""
    bad = good = 0
    rows = []
    for tick in range(10):
        reset = tick == x+1
        if tick == 0:
            bad = good = 1
        if reset:
            good = 0
        rows.append([tick,int(reset),bad,good,bad-good])
    return trace("tick|reset|sticky|cleared|stale grant",rows,sum(r[-1] for r in rows))


def lab03(x):
    rows = []
    for b in range(8):
        total = x+b
        rows.append([b,x & b,x | b,x ^ b,total & 7,total >> 3])
    return trace("operand B|AND|OR|XOR|sum low|carry",rows,sum(r[-1] for r in rows))


def lab04(x):
    q = 0
    rows = []
    for t in range(8):
        a,b,sel = t & 1,(t>>1)&1,(x>>(t%3))&1
        d = b if sel else a
        rows.append([t,a,b,sel,d,q])
        q = d
    return trace("edge|A|B|select|D|Q before edge",rows,sum(r[4] != r[5] for r in rows))


def lab05(x):
    rows = [(t,(x+t)%8,min(x+t,7),int(x+t>=8)) for t in range(10)]
    return trace("tick|wrapping|saturating|overflow seen",rows,8-x)


def lab06(x):
    # Three RV32I ADDI words including an attempted write to x0.
    regs = [0]*32
    words = [x<<20 | 0x93, 0x00308113, 0x00110013]
    rows = []
    for pc, inst in enumerate(words):
        rd, rs, imm = (inst>>7)&31,(inst>>15)&31,inst>>20
        if rd:
            regs[rd] = (regs[rs]+imm)&0xffffffff
        rows.append([4*pc,rd,rs,imm,*regs[:3]])
    return trace("PC (bytes)|rd|rs1|immediate|x0|x1|x2",rows,regs[2],words=[f"{w:08x}" for w in words])


def lab07(x):
    rows = []
    for depth in range(x+2):
        sp = 32-8*depth
        rows.append([depth,sp,max(0,sp),int(sp<0)])
    return trace("frames|requested SP (bytes)|free bytes|would overflow",rows,sum(r[-1] for r in rows))


def lab08(x):
    pending = 0
    rows = []
    for t in range(12):
        event = t in (1,3,6)
        lost = event and pending
        pending = int(event or pending)
        served = pending if t>=x else 0
        pending -= served
        rows.append([t,int(event),int(t<x),served,pending,int(lost)])
    return trace("tick|arrival|masked|served|pending|merged",rows,sum(r[-1] for r in rows))


def lab09(x):
    raw = bytes(range(0x30,0x38))
    rows = [(p,raw[p],int(p==x),int(p==x+1)) for p in range(8)]
    return trace("offset|byte|first|second",rows,int.from_bytes(raw[x:x+2],"little") if x<=6 else -1,
                 status="bounds error" if x==7 else "permitted")


def lab10(x):
    old = 0b10110100
    rows = [(b,(old>>b)&1,(x>>b)&1,((old|x)>>b)&1,(((old&~7)|x)>>b)&1) for b in range(8)]
    return trace("bit|old|blind write|OR|masked write",rows,(old&~7)|x)


def lab11(x):
    rows = [(t,int(t>=x),int(t%3==0),int(t>=x and t%3==0)) for t in range(10)]
    return trace("tick|ready|poll|ready at poll",rows,next(r[0] for r in rows if r[3])-x)


def lab12(x):
    rows = [(i,(i*(x+1))//4, i*(x+1)%4,int(i*(x+1)%4==0)) for i in range(1,9)]
    return trace("sample|timer wraps|phase|aligned",rows,len({r[2] for r in rows}))


def lab13(x):
    old = 0xF8|x
    desired = 0xA5
    rows = [(i,(old>>i)&1,(desired>>i)&1,((old&desired)>>i)&1,(desired>>i)&1) for i in range(8)]
    return trace("bit|old|desired|program only|erase then write",rows,((old&desired)^desired).bit_count())


def hamming(v):
    # Even parity at one-based positions 1, 2 and 4.
    word = [0,0,(v>>0)&1,0,(v>>1)&1,(v>>2)&1,(v>>3)&1]
    for p in (1,2,4):
        word[p-1] = sum(b for i,b in enumerate(word,1) if i&p)%2
    return word


def lab14(x):
    clean = hamming(11)
    read = clean.copy()
    if x:
        read[x-1] ^= 1
    syndrome = 0
    for i,b in enumerate(read,1):
        if b:
            syndrome ^= i
    fixed = read.copy()
    if syndrome:
        fixed[syndrome-1] ^= 1
    return trace("position|stored|read|corrected",[(i+1,*v) for i,v in enumerate(zip(clean,read,fixed))],
                 syndrome,restored=clean==fixed,page_bytes=16,erase_pages=4)


def lab15(x):
    n = 8+4*x
    rows = [(i,n if i==0 else 0,len(range(i,n,4))) for i in range(4)]
    return trace("cell|fixed writes|rotated writes",rows,max(r[2] for r in rows),assumed_limit=6)


FW = Path(__file__).resolve().parent/"firmware"


def image(x):
    return (FW/f"logger{2 if x%2 else 0}.elf").open("rb")


def lab16(x):
    from elftools.elf.elffile import ELFFile
    with image(x) as f:
        elf = ELFFile(f)
        rows = [(i,s["sh_offset"],s["sh_addr"],s["sh_size"]) for i,s in enumerate(elf.iter_sections()) if s["sh_flags"]&2]
        names = [elf.get_section(r[0]).name for r in rows]
        size = elf.get_section_by_name(".text")["sh_size"]
    return trace("section index|file byte|address|bytes",rows,size,names=names,optimization=2*(x%2))


def lab17(x):
    raw = (FW/"logger2.bin").read_bytes()
    sp,pc = struct.unpack_from("<II",raw)
    rows = [(i,b,(b >> x)&1) for i,b in enumerate(raw[:8])]
    return trace("offset|byte|selected bit",rows,sum(r[-1] for r in rows),initial_SP=hex(sp),reset_vector=hex(pc),thumb=bool(pc&1))


def lab18(x):
    recs = [bytearray.fromhex(l[1:]) for l in (FW/"logger.hex").read_text().splitlines()]
    if x:
        recs[0][3+x] ^= 1
    rows = [(i,r[0],sum(r)%256,int(sum(r)%256!=0)) for i,r in enumerate(recs)]
    return trace("record|data bytes|residue|bad",rows,sum(r[-1] for r in rows))


def bits(value, order=range(8)):
    return [(value>>i)&1 for i in order]


def lab19(x):
    byte = 0x41+x
    wire = [0]+bits(byte)+[1]
    rows = [(i,v,0 if i==0 else 2 if i==9 else 1) for i,v in enumerate(wire)]
    return trace("bit time|TX|role",rows,sum(b<<i for i,b in enumerate(wire[1:9])),
                 character=chr(byte),baud=9600,role="0 start, 1 data, 2 stop")


def lab20(x):
    data = bits(0x53)
    sent = data+[sum(data)%2]
    got = sent.copy()
    for i in range(x):
        got[i] ^= 1
    return trace("position|sent|received|changed",[(i,a,b,a^b) for i,(a,b) in enumerate(zip(sent,got))],sum(got)%2)


def lab21(x):
    tx = bits(0x90+x,range(7,-1,-1))
    rx = bits(0x32+x,range(7,-1,-1))
    rows = [(t,t%2,tx[t//2],rx[t//2],t%2) for t in range(16)]
    return trace("half cycle|SCLK|MOSI|MISO|sample",rows,sum(r[3]<<(7-i) for i,r in enumerate(rows[1::2])),
                 mode=0,command=0x90+x)


def lab22(x):
    addr = 0x48+x
    # Low data while the clock is high starts the exchange. Release ends it.
    wave = [1,0]+bits(addr<<1,range(7,-1,-1))+[int(addr!=0x4A)]
    rows = [[0,1,1,0],[1,1,0,0]]
    for v in wave[2:]:
        rows.extend([[len(rows),0,v,0],[len(rows)+1,1,v,1]])
    rows.extend([[20,0,0,0],[21,1,0,0],[22,1,1,0]])
    return trace("event|SCL|SDA|sample",rows,1-wave[-1],address=hex(addr),direction="write")


def lab23(x):
    a,b = bits(0x50+x,range(7,-1,-1)),bits(0x54,range(7,-1,-1))
    activeA = activeB = 1
    rows = []
    for i,(v,w) in enumerate(zip(a,b)):
        a_bus,b_bus = v if activeA else 1,w if activeB else 1
        line = a_bus & b_bus
        activeA &= int(v==line)
        activeB &= int(w==line)
        rows.append([i,a_bus,b_bus,line,activeA,activeB])
    return trace("bit time|A drive|B drive|SDA|A active|B active",rows,sum(rows[-1][-2:]))


TAP = [(1,0),(1,2),(3,9),(4,5),(4,5),(6,8),(6,7),(4,8),(1,2),(10,0),(11,12),(11,12),(13,15),(13,14),(11,15),(1,2)]
STATES = "Reset Idle SelectDR CaptureDR ShiftDR Exit1DR PauseDR Exit2DR UpdateDR SelectIR CaptureIR ShiftIR Exit1IR PauseIR Exit2IR UpdateIR".split()


def lab24(x):
    s = x+3
    rows = []
    for i,b in enumerate([1]*5+[0,1,0,0,1,1,0]):
        rows.append([i,b,s,TAP[s][b]])
        s = TAP[s][b]
    return trace("clock|TMS|before|after",rows,next(i+1 for i,r in enumerate(rows) if r[-1]==0),
                 path=[STATES[r[-1]] for r in rows])


def lab25(x):
    reg = 0b1011
    rows = []
    for i,b in enumerate(bits(x)[:4]):
        out = reg&1
        reg = (reg>>1)|(b<<3)
        rows.append([i,b,out,reg])
    return trace("clock|TDI|TDO|register",rows,reg)




def lab26(x):
    import re
    raw = (FW/"logger2.bin").read_bytes()
    hits = list(re.finditer(rb"[ -~]{%d,}"%(x+1),raw))
    return trace("candidate|offset|length",[(i,m.start(),len(m[0])) for i,m in enumerate(hits)] or [(0,-1,0)],
                 len(hits),strings=[m[0].decode() for m in hits])


def lab27(x):
    from elftools.elf.elffile import ELFFile
    from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB
    with image(x) as f:
        elf = ELFFile(f)
        sym = elf.get_section_by_name(".symtab").get_symbol_by_name("accept")[0]
        start = sym["st_value"] & ~1
        sec = elf.get_section_by_name(".text")
        offset = start-sec["sh_addr"]
        code = sec.data()[offset:offset+sym["st_size"]]
    ins = list(Cs(CS_ARCH_ARM, CS_MODE_THUMB).disasm(code,start))
    return trace("PC (bytes)|instruction bytes|return",[(i.address,i.size,int(i.mnemonic=="bx") ) for i in ins],
                 len(ins),assembly=[f"{i.address:04x}  {i.mnemonic} {i.op_str}" for i in ins])


def lab28(x):
    length = x+1
    rows = [(i,int(i<length),int(i<4),int(i<length and length<=4)) for i in range(8)]
    return trace("offset|requested|in buffer|safe copy",rows,max(0,length-4))


def lab29(x):
    rows = [(n,250+n,(250+n)&255,int(250+n>255)) for n in range(x+1)]
    return trace("increment|wide sum|byte sum|overflow",rows,(250+x)&255)


def lab30(x):
    last = 2
    rows = []
    for t in range(10):
        ok = t!=x
        if ok:
            last = 2+t
        rows.append([t,int(ok),last,int(not ok),last if ok else -1])
    return trace("tick|valid|cache|alarm|reported",rows,rows[x][2],missing=-1)


def lab31(x):
    rows = [(a,int(bool(x&(1<<(a//4)))),int(a<4)) for a in range(12)]
    return trace("address|permitted|policy",rows,sum(a[1]!=a[2] for a in rows),pages=["data","code","settings"])


def lab32(x):
    old = [8,8,8,8]
    new = [4,4,4,4]
    rows = [(i,old[i],new[i] if i<x else old[i],new[i] if x>=5 else old[i]) for i in range(4)]
    return trace("offset|old|in place|two slots",rows,int(len({r[2] for r in rows})>1))


def lab33(x):
    payload = b"temperature=6"
    a,b = sha256(payload).digest(),sha256(payload+bytes([x])).digest()
    rows = [(i,u,v,(u^v).bit_count()) for i,(u,v) in enumerate(zip(a,b))]
    return trace("offset|original|appended|different bits",rows,sum(r[-1] for r in rows),algorithm="SHA-256")


def lab34(x):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.exceptions import InvalidTag
    # Fresh key and nonce for each call. Only decisions are recorded.
    import secrets
    box = AESGCM(AESGCM.generate_key(bit_length=128))
    nonce = secrets.token_bytes(12)
    record = box.encrypt(nonce,b"reading!",b"v1")
    rows = []
    for i in range(9):
        copy = bytearray(record)
        if i:
            copy[i-1] ^= 1<<x
        try:
            ok = box.decrypt(nonce,bytes(copy),b"v1")==b"reading!"
        except InvalidTag:
            ok = False
        rows.append([i,int(i>0),int(ok)])
    return trace("case|changed|accepted",rows,sum(r[-1] for r in rows))


def boot(version, changed=False, other=False, floor=3):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.exceptions import InvalidSignature
    key = Ed25519PrivateKey.generate()
    trusted = (Ed25519PrivateKey.generate() if other else key).public_key()
    record = struct.pack(">I",version)+(FW/"logger2.bin").read_bytes()
    sig = key.sign(record)
    if changed:
        record = record[:-1]+bytes([record[-1]^1])
    try:
        trusted.verify(sig,record)
    except InvalidSignature:
        return 0,0
    return 1,int(struct.unpack(">I",record[:4])[0]>=floor)


def lab35(x):
    rows = [(i,*boot(x,bool(i&1),bool(i&2),0)) for i in range(4)]
    return trace("case|signature valid|boot",rows,sum(r[-1] for r in rows),
                 version=x,cases=["original","edited","other key","both"])


def lab36(x):
    rows = [(v,*boot(v,floor=x)) for v in range(8)]
    return trace("version|signature valid|boot",rows,sum(r[-1] for r in rows),minimum=x)


def lab37(x):
    # Power loss after x complete steps. A is retained until B is confirmed.
    rows = []
    for n in range(8):
        state = update(n)
        rows.append([n,*state])
    return trace("cut after step|written|checked|trial|confirmed|restart version",rows,rows[x][-1],
                 selected_cut=x,active="B" if x>=6 else "A")


def update(cut, corrupt=False, healthy=True):
    """Persist a separate candidate and activate only after a successful trial."""
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.exceptions import InvalidSignature
    signing = Ed25519PrivateKey.generate()
    image = struct.pack(">I",4)+(FW/"logger2.bin").read_bytes()
    sig = signing.sign(image)
    slot = bytearray()
    checked = trial = confirmed = 0
    active = 3
    for step in range(1,cut+1):
        if step==2:
            slot.extend(image[:32])
        elif step==3:
            slot.extend(image[32:])
            if corrupt:
                slot[-1] ^= 1
        elif step==4:
            try:
                signing.public_key().verify(sig,bytes(slot))
                checked = int(int.from_bytes(slot[:4],"big")>=active)
            except InvalidSignature:
                checked = 0
        elif step==5 and checked:
            trial = 1
        elif step==6 and trial and healthy:
            confirmed = 1
            active = int.from_bytes(slot[:4],"big")
    return [int(len(slot)==len(image)),checked,trial,confirmed,active]


def lab38(x):
    fs = 8
    f = x+1
    rows = [(i,round(sin(2*pi*f*i/fs),6),round(sin(2*pi*(f+fs)*i/fs),6)) for i in range(16)]
    return trace("sample|tone (a.u.)|higher tone (a.u.)",rows,min(f,fs-f),sample_rate_Hz=fs,tone_Hz=f)


def sensor(level, seed=721, n=64):
    rng = Random(seed)
    return [(i,i%2,round(rng.gauss(0,1),6)) for i in range(n)]


def lab39(x):
    rows = [(i,(2*b-1)*(x+1),e,round((2*b-1)*(x+1)+e,6)) for i,b,e in sensor(x)]
    return trace("sample|signal|noise|sum",rows,round(10*log10(mean(r[1]**2 for r in rows)/mean(r[2]**2 for r in rows)),4),unit="arbitrary amplitude",seed=721)


def lab40(x):
    rows = [(i,b,round(b*x/4+e,6)) for i,b,e in sensor(x)]
    a,b = [[r[k] for r in rows] for k in (1,2)]
    u,v = [[t-mean(z) for t in z] for z in (a,b)]
    r = sum(i*j for i,j in zip(u,v))/sqrt(sum(t*t for t in u)*sum(t*t for t in v))
    return trace("sample|public group|sensor (a.u.)",rows,round(r,6),seed=721)


def welch(a,b):
    u,v = variance(a)/len(a),variance(b)/len(b)
    if u+v==0:
        raise ValueError("No estimated sampling variance")
    se = sqrt(u+v)
    df = (u+v)**2/(u*u/(len(a)-1)+v*v/(len(b)-1))
    return (mean(a)-mean(b))/se, se, df


def lab41(x):
    rows = [(i,b,round(e+b*x/4,6)) for i,b,e in sensor(x)]
    a,b = [[z for i,g,z in rows if g==j] for j in (1,0)]
    t,se,df = welch(a,b)
    diff = mean(a)-mean(b)
    return trace("sample|group|sensor (a.u.)",rows,round(t,6),difference=round(diff,6),
                 df=round(df,5),approx_95_normal=[round(diff+s*1.96*se,5) for s in (-1,1)],seed=721)


def lab42(x):
    rows = []
    for j in range(80):
        samples = sensor(0,100+j)
        t,_,_ = welch(*[[e for i,g,e in samples if g==k] for k in (1,0)])
        rows.append([j,round(t,6),int(abs(t)>(x+1)/2)])
    return trace("trial|t statistic|flag",rows,sum(r[-1] for r in rows),cutoff=(x+1)/2,first_seed=100)


def lab43(x):
    rows = [(i,int(i<=x),1,int(i==x)) for i in range(8)]
    return trace("position|early work|full work|marker",rows,x+1)


def lab44(x):
    rng = Random(98)
    rows = []
    for i in range(48):
        noise = rng.randrange(-x,x+1)
        rows.append([i,10+noise,16+noise,16+noise])
    return trace("trial|short path|long path|balanced path",rows,max(r[1] for r in rows)-min(r[2] for r in rows),
                 units="simulated ticks",seed=98)


def lab45(x):
    rows = [(i,(i//4)%2,((i//4)%2-(((i-1)//4)%2) if i else 0)*(x+1)) for i in range(24)]
    return trace("tick|driver|pickup (a.u.)",rows,max(r[-1] for r in rows))


def lab46(x):
    samples = [0]*8+[8]+[0]*15
    rows = [(i,v,round(sum(samples[max(0,i-x):i+1])/(x+1),5)) for i,v in enumerate(samples)]
    return trace("tick|input (a.u.)|filtered (a.u.)",rows,max(r[-1] for r in rows))


def lab47(x):
    rows = [(i,i,i^(1<<x),abs(i-(i^(1<<x)))) for i in range(16)]
    return trace("case|input|output|absolute error",rows,max(r[3] for r in rows))


def lab48(x):
    rows = [(i,i&~(1<<x),int(i!=(i&~(1<<x)))) for i in range(16)]
    return trace("input|stuck low|exposed",rows,sum(r[2] for r in rows))


def lab49(x):
    state = 0
    rows = []
    for i in range(10):
        raw = 3 if i==x else state
        alarm = raw==3
        state = 0 if alarm else (raw+1)%3
        rows.append([i,raw,int(alarm),state,int(raw==2)])
    return trace("tick|observed|alarm|next|publish",rows,sum(r[-1] for r in rows))


def lab50(x):
    previous = 0
    rows = []
    for i in range(12):
        v = int(1<=i<2+x or i>=8)
        rows.append([i,v,int(v and not previous)])
        previous = v
    return trace("edge|ready|pulse",rows,sum(r[-1] for r in rows))


def lab51(x):
    rows = []
    for t in range(8):
        a,b,c = bits(t^x)[:3]
        rows.append([t,a,b,c,(a&b)|(b&c)|(a&c),int(a+b+c in (1,2))])
    return trace("pattern|A|B|C|vote|mismatch",rows,rows[0][4])


def lab52(x):
    age = 0
    rows = []
    for t in range(12):
        beat = int(t in (0,x+1,10))
        age = 0 if beat else age+1
        reset = int(age==4)
        rows.append([t,beat,age,reset])
        if reset:
            age = 0
    return trace("tick|heartbeat|age|reset",rows,sum(r[-1] for r in rows))


def lab53(x):
    rows = [(i,i.bit_count(),i.bit_count()%2,int(i!=0 and i.bit_count()%2==0)) for i in range(1,2**(x+1))]
    return trace("error mask|weight|detected|missed",rows,sum(r[-1] for r in rows))


def lab54(x):
    rows = []
    for v in (0,1):
        a,b,c = [v^i for i in bits(x)[:3]]
        rows.append([v,a,b,c,int(a+b+c>=2),int(0<a+b+c<3)])
    return trace("correct bit|A|B|C|vote|alarm",rows,sum(r[0]!=r[4] for r in rows))


def lab55(x):
    rows = []
    for n in range(8):
        valid,ready,reset = bits(n)[:3]
        bad = valid and ready
        publish = bad and (not reset or not (x&1))
        rows.append([n,valid,ready,reset,int(publish),int(publish and reset)])
    return trace("case|valid|ready|reset|publish|violation",rows,sum(r[-1] for r in rows))


def lab56(x):
    # A pending request must be served on the first ready cycle, including tick 3.
    rows = []
    for d in range(1,x+2):
        misses = sum(not any(seq) for seq in product((0,1),repeat=d))
        fair_misses = sum(not any(seq) and (d<3 or seq[2]) for seq in product((0,1),repeat=d))
        rows.append([d,2**d,misses,fair_misses])
    return trace("depth|histories|waiting|waiting with assumption",rows,rows[-1][-1])


def lab57(x):
    rows = [(n,int(n<=x),int(n==7 and n<=x),int(n==3 and n<=x)) for n in range(8)]
    return trace("case|executed|approval seen|defect exposed",rows,100*(x+1)/8)


def lab58(x):
    rows = []
    for i in range(8):
        expected = int(i==7)
        observed = lab01(x)["rows"][i][5]
        rows.append([i,expected,observed,int(expected!=observed)])
    return trace("case|golden|candidate|difference",rows,sum(r[3] for r in rows))


def lab59(x):
    rows = []
    for v in range(8):
        signed,current = boot(v,changed=bool(x&1),floor=3)
        framed = int(not (x&2))
        healthy = int(not (x&4))
        rows.append([v,signed,current,framed,healthy,current&framed&healthy])
    return trace("version|signature|current and signed|frame ok|healthy|commit",rows,sum(r[-1] for r in rows))


def lab60(x):
    checks = [lab01(7 if not x&1 else 3)["summary"]==0,
              lab20(1)["summary"]==1,lab35(4)["summary"]==1,
              lab37(4)["summary"]==3,abs(lab41(6 if x&2 else 0)["summary"])<3,
              lab54(3 if x&4 else 1)["summary"]==0,lab55(1)["summary"]==0]
    rows = [(i,int(ok),int(not ok)) for i,ok in enumerate(checks)]
    return trace("check|pass|investigate",rows,sum(r[2] for r in rows),
                 checks=["access","UART parity","signature","restart","public sensor groups","voter","reset"])
