#!/usr/bin/env python3
"""
r32_odd_power_global_sos_cert.py

100% STDLIB-ONLY, ZERO-FLOAT, ZERO-ISQRT, ZERO-INTEGRATION, ZERO-GRID, ZERO-PI,
ZERO-LOG2, ZERO-INFINITE-TAIL PURE-RATIONAL CONTINUUM PARITY-BREAK CERTIFICATE
via:
  (1) Exact Odd-Power Annihilation Identity:
        (1 - 2s)_+^(2r+1) - (1 - 2(1-s))_+^(2r+1) = (1 - 2s)^(2r+1)  on all of [0, 1]
      => Q_k(P)(x) == 0 IDENTICALLY on all of Delta_k for every odd k >= D + 2,
      and Q_k(P)(x) = 2^(k-1) (prod x_j) R_k(x) with ZERO 1/(prod x_j) singularity!
  (2) 1-Line All-Positive Bernstein Positivity on [0, 1/2]:
        P(s) = (1 - 2s)^3 sum_j beta_j C(deg_Q, j) t^j (1 - t)^(deg_Q - j) >= 0
      (t = (1 - 2s)^2 in [0, 1], every beta_j > 0), O((1/2 - s)^3) clearing App C.1 & C.2.
  (3) Exact Closed-Form Rational Liouville (1839) Dirichlet Moments E_Dir[R_k^q]
      computed via exact Bernoulli-Bell power-sum expansion (log(sinh z / z)) and pure-int
      multinomial G^k, verified against exact conservation sum rule P(0) + sum S_k == 1.
  (4) Exact Global Univariate Weighted Sum-of-Squares Certificates (Magron, Safey El Din,
      & Schweighofer, J. Symb. Comput. 93 (2019), 200-220):
        Phi_k(t)     = sum_j a_j h_j(t)^2   (a_j in Q_(>0), h_j in Q[t])
        Phi_k(t) - t = sum_j b_j g_j(t)^2   (b_j in Q_(>0), g_j in Q[t])
      proving max(0, t) <= Phi_k(t) for ALL real t in R (ZERO range bounds, ZERO grids,
      ZERO 2D/4D integration, ZERO isqrt, ZERO floats, ZERO Volterra/Fourier/Bromwich!).

Four certified tiers in a single < 6 s pure-Fraction python3 -I run:
  - P13_SOS_ZERO_K13     (D=13, c_13 < 0 => C_(13+)^+ == 0 identically, M > 2.021)
  - P15_QUARTIC_ONLY_SOS (D=15, PURE QUARTIC deg-4 SOS on k=3,5 + 1-sq on k=7..13, M > 2.059)
  - P15_NACRE_0D_UPGRADE (D=15, Nacre 005 P_15 upgraded 2D 2.0503 -> 0D M > 2.097!)
  - P19_SOS_RECORD       (D=19, E_odd=1000, P(0)=107/125, M > 2.224 >> Paper 06 2.1293!)

Provenance tag:
  [100% Pure Rational Algebra (python3 -I, zero float, zero isqrt, zero pi, zero log 2,
   zero numerical integration) + Liouville (1839) + Magron-Safey El Din-Schweighofer (2019)
   | Full reference even-Omega simplex (t = inf, ZERO Fourier cosines, ZERO S_(2m),
   ZERO Type II, ZERO rough cut), conditional on the single prime-free even-Omega projection
   inequality E[R_P^(even)] <= E_ref[R_P^(even)]; fixed-shift +2 evaluation remains open.]

Usage:
  python3 -I r32_odd_power_global_sos_cert.py
  python3 -I r32_odd_power_global_sos_cert.py --write --json out.json
  python3 -I r32_odd_power_global_sos_cert.py --red [bad_bernstein|bad_sos_pos|bad_sos_sub|bad_sum_rule|overshoot_M]
"""

import argparse
import json
import sys
import time
from fractions import Fraction
from math import comb, factorial, gcd

assert __debug__, "Do not run with -O; assertions are the proof checks."

FACS = [factorial(i) for i in range(220)]

WITNESS_TIERS = json.loads(r"""[{"name":"P13_SOS_ZERO_K13","D":13,"beta_int":[5230,1860,1586,1200,983,833],"c_direct":null,"env_map":{"3":6,"5":4,"7":2,"9":2,"11":2},"witnesses":{"3":{"deg":6,"phi":[[11029,500000],[72111,125000],[2984817,1000000],[-9746857,1000000],[3215683,200000],[-2608233,200000],[4137117,1000000]],"sos_pos":[[[11029,500000],[[1,1],[144222,11029],[-21687977954089909408949,1102900000000000000000],[656834446251946579744703,220580000000000000000000]]],[[22186111980657610871298521,275725000000000000000000000],[[0,1],[1,1],[80842054926238264127484206213,8874444792263044348519408400],[-45877914094721404667089733047,6655833594197283261389556300]]],[[87503274079540080401998604378346304035718023085145584513624116953,332791679709864163069477815000000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-11747266239478752051120268828587033014120238594493108999581444344491,17500654815908016080399720875669260807143604617029116902724823390600]]],[[3423236434701519326118842624184047403168163429285344294794715899467646422711118204399284211387,126004714674537715778877990304818677811433953242609641699618728412320000000000000000000000000000000],[[0,1],[0,1],[0,1],[1,1]]]],"sos_sub":[[[11029,500000],[[1,1],[-105778,11029],[28422418409321261786668211,1323480000000000000000000],[-29915544459838267551176377,2205800000000000000000000]]],[[2776431113595803754836300881,330870000000000000000000000000],[[0,1],[1,1],[-102564385901409095183277098411,27764311135958037548363008810],[42460858627824440994477888704,13882155567979018774181504405]]],[[22602118855877351315637159997971380554841457684326883784386872539477931,19990304017889787034821366343200000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-125010112852417198677592092271975899645971823159423982289982834678817251,113010594279386756578185799989856902774207288421634418921934362697389655]]],[[29379314242295141254462715072061198451024758713674236129564070174332335981710361842807375468081,1695158914190801348672786999847853541613109326324516283829015440460844825000000000000000000000000000],[[0,1],[0,1],[0,1],[1,1]]]]},"5":{"deg":4,"phi":[[33879,500000],[217989,500000],[965631,1000000],[849311,1000000],[256953,1000000]],"sos_pos":[[[33879,500000],[[1,1],[72663,22586],[1317530156589811320576397,677580000000000000000000]]],[[46149589131260756730748679,56465000000000000000000000000],[[0,1],[1,1],[13615189362656924073635753,14199873578849463609461132]]],[[26763169600915318548788030035821608147933493488107582895020532521,2129981036827419541419169800000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1]]]],"sos_sub":[[[33879,500000],[[1,1],[-282011,67758],[-81298264636029698918815373,50818500000000000000000000]]],[[36790126097183389890182007289,4234875000000000000000000000000],[[0,1],[1,1],[-1346649381521371421794042155103,441481513166200678682184087468]]],[[336551866785325227181647275570803616361166972159424485017548700269736699883,124166675577993940879364274600375000000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1]]]]},"7":{"deg":2,"phi":[[27001,1000000],[1,2],[62500,27001]],"sos_pos":[[[62500,27001],[[27001,250000],[1,1]]]],"sos_sub":[[[62500,27001],[[-27001,250000],[1,1]]]]},"9":{"deg":2,"phi":[[79263,20000000],[1,2],[1250000,79263]],"sos_pos":[[[1250000,79263],[[79263,5000000],[1,1]]]],"sos_sub":[[[1250000,79263],[[-79263,5000000],[1,1]]]]},"11":{"deg":2,"phi":[[56339,200000000],[1,2],[12500000,56339]],"sos_pos":[[[12500000,56339],[[56339,50000000],[1,1]]]],"sos_sub":[[[12500000,56339],[[-56339,50000000],[1,1]]]]}}},{"name":"P15_QUARTIC_ONLY_SOS","D":15,"beta_int":[6588,1890,1904,1350,1124,954,830],"c_direct":null,"env_map":{"3":4,"5":4,"7":2,"9":2,"11":2,"13":2},"witnesses":{"3":{"deg":4,"phi":[[27,1000],[11,20],[5,2],[-93,20],[11,4]],"sos_pos":[[[11,4],[[-2,25],[-93,110],[1,1]]],[[4287,4400],[[1958,21435],[1,1]]],[[27227,21435000],[[1,1]]]],"sos_sub":[[[11,4],[[12,125],[-93,110],[1,1]]],[[139,22000],[[-198,695],[1,1]]],[[19863,17375000],[[1,1]]]]},"5":{"deg":4,"phi":[[9,125],[11,25],[91,100],[7,10],[9,50]],"sos_pos":[[[9,50],[[31,50],[35,18],[1,1]]],[[281,45000],[[135,281],[1,1]]],[[24003,17562500],[[1,1]]]],"sos_sub":[[[9,50],[[-1,2],[35,18],[1,1]]],[[737,1800],[[-189,737],[1,1]]],[[27,368500],[[1,1]]]]},"7":{"deg":2,"phi":[[121,4000],[1,2],[250,121]],"sos_pos":[[[250,121],[[121,1000],[1,1]]]],"sos_sub":[[[250,121],[[-121,1000],[1,1]]]]},"9":{"deg":2,"phi":[[19,4000],[1,2],[250,19]],"sos_pos":[[[250,19],[[19,1000],[1,1]]]],"sos_sub":[[[250,19],[[-19,1000],[1,1]]]]},"11":{"deg":2,"phi":[[1,2000],[1,2],[125,1]],"sos_pos":[[[125,1],[[1,500],[1,1]]]],"sos_sub":[[[125,1],[[-1,500],[1,1]]]]},"13":{"deg":2,"phi":[[1,50000],[1,2],[3125,1]],"sos_pos":[[[3125,1],[[1,12500],[1,1]]]],"sos_sub":[[[3125,1],[[-1,12500],[1,1]]]]}}},{"name":"P15_NACRE_0D_UPGRADE","D":15,"beta_int":null,"c_direct":[[6969,1000],[-3837,125],[38987,500],[-58531,500],[51353,500],[-12179,250],[9657,1000]],"env_map":{"3":8,"5":4,"7":2,"9":2,"11":2,"13":2},"witnesses":{"3":{"deg":8,"phi":[[2031,200000],[9003,15625],[161807,25000],[-719011,15625],[176748887,1000000],[-390704643,1000000],[49777691,100000],[-42484799,125000],[12044757,125000]],"sos_pos":[[[2031,200000],[[1,1],[96032,3385],[-491966603757947671964505653,5077500000000000000000000],[47626549612461354517153921,1692500000000000000000000],[1888453792493079594223743049,50775000000000000000000000]]],[[45173027144130573919970327081,169250000000000000000000000000],[[0,1],[1,1],[7819253520768685778973708801141,451730271441305739199703270810],[-34095616323390330682461730643559,903460542882611478399406541620],[19499343417907528695704454214233,1129325678603264347999258177025]]],[[782751256398429237658170934244662552403797522508099626006603892733882908919923,169398851790489652199888726553750000000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-1463014616140715990020986068015269326230103807274519969209962989583112322710933,782751256398429237658170934244662552403797522508099626006603892733882908919923],[6027615145061491077824058067146030807925375145325709576547062513066812597751041,7827512563984292376581709342446625524037975225080996260066038927338829089199230]]],[[100801176556430380604905465247229106340540746506950326030628609996089478787296231955810865847331687065267,234825376919528771297451280273398765721139256752429887801981167820164872675976900000000000000000000000000000],[[0,1],[0,1],[0,1],[1,1],[-68118334523421520099617493281999506683066677453797233752273802122080063342527058549378090365441377636891,100801176556430380604905465247229106340540746506950326030628609996089478787296231955810865847331687065267]]],[[865911476756387447920272306809072629297356063082624335618668571965527369508243915346214875670883318593878134038775102200117923209,37800441208661392726839549467710914877702779940106372261485728748533554545236086983429074692749382649475125000000000000000000000000000],[[0,1],[0,1],[0,1],[0,1],[1,1]]]],"sos_sub":[[[2031,200000],[[1,1],[-211904,10155],[47201513201338481440328237,476015625000000000000000],[-114196338106723772434517197,677000000000000000000000],[4809901751225792052353402987,50775000000000000000000000]]],[[580041475193848064897783551,15867187500000000000000000000],[[0,1],[1,1],[-8624447055028411539332360973053,1113679632372188284603744417920],[6446608676343706693209662176047,371226544124062761534581472640],[-43785733900450267411251944765179,3712265441240627615345814726400]]],[[473417245730154477082756194180879785279939014207885455996316160329795553,19117577917765988467090034029541015625000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-93592020220099525518815096698389820228147606776310382433327473816239003185,30298703726729886533296396427576306257916096909304669183764234261106915392],[365260515667441218881187265721308442155112179298436823574106079481595722409,151493518633649432666481982137881531289580484546523345918821171305534576960]]],[[1957567656922830115971980479091226791858382551274449015310494005168421128177515012585385580535198339603,6205174523234280762019101988367627521621216647025596248834915176674696272281600000000000000000000000000000],[[0,1],[0,1],[0,1],[1,1],[-1921735383512112659724498633294769161464820827233069256117894467778435552453755868117211273731776786655,1957567656922830115971980479091226791858382551274449015310494005168421128177515012585385580535198339603]]],[[7237669625051210618728733049951682794610344920560010523451329942040941865823511943050431743877177323716272751247582765353774863,489391914230707528992995119772806697964595637818612253827623501292105282044378753146346395133799584900750000000000000000000000000000],[[0,1],[0,1],[0,1],[0,1],[1,1]]]]},"5":{"deg":4,"phi":[[19291,250000],[448169,1000000],[417649,500000],[66867,125000],[54931,500000]],"sos_pos":[[[19291,250000],[[1,1],[448169,154328],[4598750158830849912491649,3858200000000000000000000]]],[[292209009431574338123599141,482275000000000000000000000000],[[0,1],[1,1],[2872815266936825568530159319,4675344150905189409977586256]]],[[12793429347557600936721528535404482776209916703779764114177345432449,2922090094315743381235991410000000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1]]]],"sos_sub":[[[19291,250000],[[1,1],[-551831,154328],[-3667648515008009333840071,3617062500000000000000000]]],[[2347754368742164309108809661,452132812500000000000000000000],[[0,1],[1,1],[-89025202185384798702300220001,37564069899874628945740954576]]],[[28046789418528541664862814412004757680661681852244563290542831537322089,20634559881522928498026647411132812500000000000000000000000000000000000000],[[0,1],[0,1],[1,1]]]]},"7":{"deg":2,"phi":[[128149,4000000],[1,2],[250000,128149]],"sos_pos":[[[250000,128149],[[128149,1000000],[1,1]]]],"sos_sub":[[[250000,128149],[[-128149,1000000],[1,1]]]]},"9":{"deg":2,"phi":[[222929,40000000],[1,2],[2500000,222929]],"sos_pos":[[[2500000,222929],[[222929,10000000],[1,1]]]],"sos_sub":[[[2500000,222929],[[-222929,10000000],[1,1]]]]},"11":{"deg":2,"phi":[[204851,400000000],[1,2],[25000000,204851]],"sos_pos":[[[25000000,204851],[[204851,100000000],[1,1]]]],"sos_sub":[[[25000000,204851],[[-204851,100000000],[1,1]]]]},"13":{"deg":2,"phi":[[923987,40000000000],[1,2],[2500000000,923987]],"sos_pos":[[[2500000000,923987],[[923987,10000000000],[1,1]]]],"sos_sub":[[[2500000000,923987],[[-923987,10000000000],[1,1]]]]}}},{"name":"P19_SOS_RECORD","D":19,"beta_int":[9664,1709,2934,1591,1496,1236,1077,954,856],"c_direct":null,"env_map":{"3":8,"5":4,"7":2,"9":2,"11":2,"13":2,"15":2,"17":2},"witnesses":{"3":{"deg":8,"phi":[[227,40000],[555769,1000000],[11404221,1000000],[-109170693,1000000],[516361203,1000000],[-42004639,31250],[982419887,500000],[-1513735099,1000000],[239355597,500000]],"sos_pos":[[[227,40000],[[1,1],[555769,11350],[-38554968965613505533640841,170250000000000000000000],[3832762095366905954769269,22700000000000000000000],[4833637388570386788020381,141875000000000000000000]]],[[1251473256044265756136470907,3405000000000000000000000000],[[0,1],[1,1],[628770547607986121881575634526,31286831401106643903411772675],[-566759756536531873185160187319,10011786048354126049091767256],[5336879818767692215649907947079,156434157005533219517058863375]]],[[683220343654489270840700662918571408454129899887134917713243962043306656679,28158148260995979513070595407500000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-3319683997778748068262115623670214960121250602527397636198947545134442986165,1366440687308978541681401325837142816908259799774269835426487924086613313358],[4618351518874129230725017358677042237060275305904527109289766804363807844366,3416101718272446354203503314592857042270649499435674588566219810216533283395]]],[[5500918254622266966782760493561762848475322976145054526717575156490725491975370821006545162519335547,5465762749235914166725605303348571267633039199097079341705951696346453253432000000000000000000000000000],[[0,1],[0,1],[0,1],[1,1],[-4667626905966362134666375434898592635140576033652288613242804896440562467447673484890193109067973480,5500918254622266966782760493561762848475322976145054526717575156490725491975370821006545162519335547]]],[[59563364035505225830972580144786018416513198638653978478972215905651484985423940488963817081924104264965519941339059809201,1719036954569458427119612654238050890148538430045329539599242236403351716242303381564545363287292358437500000000000000000000000],[[0,1],[0,1],[0,1],[0,1],[1,1]]]],"sos_sub":[[[227,40000],[[1,1],[-444231,11350],[78658343721435495377986237,340500000000000000000000],[-514638473552352717709495509,1135000000000000000000000],[162141641567183539767430667,567500000000000000000000]]],[[604946576934142549197124201,6810000000000000000000000000],[[0,1],[1,1],[-119450568584306862235240935777,15123664423353563729928105025],[11097983453125764516404253220263,604946576934142549197124201000],[-3940456196220583877160624527469,302473288467071274598562100500]]],[[2506881200988523913565435335320446025573030401402616819753819829656214053,54445191924072829427741178090000000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-84648773785580374014761519527825524045983009013912920914237820054302563063,25068812009885239135654353353204460255730304014026168197538198296562140530],[35822172043024197955843398888658705942865228162220831241931427262088768169,12534406004942619567827176676602230127865152007013084098769099148281070265]]],[[1635476595874716651656665738627518253029121610263104918485736633418322730823076761828212522144634801,3008257441186228696278522402384535230687636481683140183704583795587456863600000000000000000000000000000],[[0,1],[0,1],[0,1],[1,1],[-1784413325216459909041771428531391405680191379047338906114505544217160505152482817647509527881398246,1635476595874716651656665738627518253029121610263104918485736633418322730823076761828212522144634801]]],[[414253156089937521784647262959950001565830563044559856643180111092801674572791588427316871666724280805216233106144008877,20443457448433958145708321732843978162864020128288811481071707917729034135288459522852656526807935012500000000000000000000000],[[0,1],[0,1],[0,1],[0,1],[1,1]]]]},"5":{"deg":4,"phi":[[72847,1000000],[221899,500000],[222327,250000],[324447,500000],[249,1600]],"sos_pos":[[[72847,1000000],[[1,1],[221899,72847],[997047693375975269037029,682940625000000000000000]]],[[231755782202829576459548437,341470312500000000000000000000],[[0,1],[1,1],[334150846939463775952301929,463511564405659152919096874]]],[[118425305043028944135846448988376822954386923492312608197883375389,20369160545170568243514999345703125000000000000000000000000000000000000],[[0,1],[0,1],[1,1]]]],"sos_sub":[[[72847,1000000],[[1,1],[-278101,72847],[-1787732673905640950164033,1456940000000000000000000]]],[[4663498846004226296599311951,728470000000000000000000000000],[[0,1],[1,1],[-24470432165832653881567741333,9326997692008452593198623902]]],[[3502970881359555077724449822516080305158235657415410051829009110176063,1865399538401690518639724780400000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1]]]]},"7":{"deg":2,"phi":[[138879,4000000],[1,2],[250000,138879]],"sos_pos":[[[250000,138879],[[138879,1000000],[1,1]]]],"sos_sub":[[[250000,138879],[[-138879,1000000],[1,1]]]]},"9":{"deg":2,"phi":[[277569,40000000],[1,2],[2500000,277569]],"sos_pos":[[[2500000,277569],[[277569,10000000],[1,1]]]],"sos_sub":[[[2500000,277569],[[-277569,10000000],[1,1]]]]},"11":{"deg":2,"phi":[[166681,200000000],[1,2],[12500000,166681]],"sos_pos":[[[12500000,166681],[[166681,50000000],[1,1]]]],"sos_sub":[[[12500000,166681],[[-166681,50000000],[1,1]]]]},"13":{"deg":2,"phi":[[48099,800000000],[1,2],[50000000,48099]],"sos_pos":[[[50000000,48099],[[48099,200000000],[1,1]]]],"sos_sub":[[[50000000,48099],[[-48099,200000000],[1,1]]]]},"15":{"deg":2,"phi":[[952809,400000000000],[1,2],[25000000000,952809]],"sos_pos":[[[25000000000,952809],[[952809,100000000000],[1,1]]]],"sos_sub":[[[25000000000,952809],[[-952809,100000000000],[1,1]]]]},"17":{"deg":2,"phi":[[197927,4000000000000],[1,2],[250000000000,197927]],"sos_pos":[[[250000000000,197927],[[197927,1000000000000],[1,1]]]],"sos_sub":[[[250000000000,197927],[[-197927,1000000000000],[1,1]]]]}}}]""")


def mk_frac(pair):
    return Fraction(pair[0], pair[1])


def div_floor(a, b):
    assert b > 0
    return a // b


def div_ceil(a, b):
    assert b > 0
    return -((-a) // b)


def ceil_rat(f, den=10 ** 8):
    return Fraction(div_ceil(f.numerator * den, f.denominator), den)


def floor_rat(f, den=10 ** 8):
    return Fraction(div_floor(f.numerator * den, f.denominator), den)


def fmt_dec6(fr):
    neg = fr < 0
    q = -fr if neg else fr
    v = div_floor(q.numerator * 10 ** 6, q.denominator)
    s = f"{v // 10**6}.{v % 10**6:06d}"
    return ("-" + s) if neg else s


def fpair(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def log_sinh_over_z(M):
    a = [Fraction(1, FACS[2 * b + 1]) for b in range(M + 1)]
    beta = [Fraction(0)] * (M + 1)
    for b in range(1, M + 1):
        s = b * a[b]
        for j in range(1, b):
            s -= j * beta[j] * a[b - j]
        beta[b] = s / b
    return beta


def build_H_polys(M):
    beta = log_sinh_over_z(M)
    H = [{tuple([0] * M): Fraction(1)}]
    for m in range(1, M + 1):
        cur = {}
        for b in range(1, m + 1):
            c_b = Fraction(b, m) * beta[b]
            for mon, val in H[m - b].items():
                nm = list(mon)
                nm[b - 1] += 1
                t_nm = tuple(nm)
                cur[t_nm] = cur.get(t_nm, Fraction(0)) + c_b * val
        H.append({k: v for k, v in cur.items() if v != 0})
    return H


def exact_moments_k3(c, D, q_max):
    M = (D - 3) // 2
    Rk = {}
    pref = Fraction(4, 12)
    for m in range(M + 1):
        d = 3 + 2 * m
        gm = pref * FACS[d] * c[m]
        for a in range(m + 1):
            for b in range(m - a + 1):
                g = m - a - b
                Rk[(a, b, g)] = Rk.get((a, b, g), Fraction(0)) + gm / (
                    FACS[2 * a + 1] * FACS[2 * b + 1] * FACS[2 * g + 1]
                )
    lcm_d = 1
    for v in Rk.values():
        lcm_d = lcm_d * v.denominator // gcd(lcm_d, v.denominator)
    Rk_i = {k: int(v * lcm_d) for k, v in Rk.items() if v != 0}
    cur = {(0, 0, 0): 1}
    eqs = [Fraction(1)]
    for q in range(1, q_max + 1):
        nxt = {}
        for (a1, b1, g1), v1 in cur.items():
            for (a2, b2, g2), v2 in Rk_i.items():
                key = (a1 + a2, b1 + b2, g1 + g2)
                nxt[key] = nxt.get(key, 0) + v1 * v2
        cur = nxt
        by_S = {}
        for (a, b, g), v in cur.items():
            S = a + b + g
            by_S[S] = by_S.get(S, 0) + v * FACS[2 * a] * FACS[2 * b] * FACS[2 * g]
        tot = sum(Fraction(2 * num, FACS[2 + 2 * S]) for S, num in by_S.items())
        eqs.append(tot / (lcm_d ** q))
    return eqs


def exact_moments_general(k, c, D, q_max):
    M = (D - k) // 2
    Hk = build_H_polys(M)
    Rk = {}
    pref = Fraction(2 ** (k - 1), FACS[k] * FACS[k - 1])
    for m in range(M + 1):
        d = k + 2 * m
        gm = pref * FACS[d] * c[(d - 3) // 2]
        for mon, val in Hk[m].items():
            Rk[mon] = Rk.get(mon, Fraction(0)) + gm * val
    lcm_d = 1
    for v in Rk.values():
        lcm_d = lcm_d * v.denominator // gcd(lcm_d, v.denominator)
    Rk_i = {mon: int(v * lcm_d) for mon, v in Rk.items() if v != 0}
    W_max = M * q_max
    G_i = {}

    def gen(idx, rem, cur):
        if idx == M:
            B = sum((b + 1) * r for b, r in enumerate(cur))
            den = 1
            for r in cur:
                den *= FACS[r]
            num = FACS[2 * B]
            assert num % den == 0
            G_i[tuple(cur)] = num // den
            return
        b = idx + 1
        for r in range(rem // b + 1):
            cur.append(r)
            gen(idx + 1, rem - b * r, cur)
            cur.pop()

    gen(0, W_max, [])

    def mul_t_i(X, Y):
        Xb, Yb = {}, {}
        for mon, v in X.items():
            Xb.setdefault(sum((b + 1) * e for b, e in enumerate(mon)), []).append((mon, v))
        for mon, v in Y.items():
            Yb.setdefault(sum((b + 1) * e for b, e in enumerate(mon)), []).append((mon, v))
        res = {}
        for w1, l1 in Xb.items():
            for w2, l2 in Yb.items():
                if w1 + w2 > W_max:
                    continue
                for m1, v1 in l1:
                    for m2, v2 in l2:
                        nm = tuple(a + b for a, b in zip(m1, m2))
                        res[nm] = res.get(nm, 0) + v1 * v2
        return res

    res = {tuple([0] * M): 1}
    base = G_i
    e = k
    while e > 0:
        if e & 1:
            res = mul_t_i(res, base)
        e >>= 1
        if e:
            base = mul_t_i(base, base)
    Gk = res
    fk1 = FACS[k - 1]
    cur = {tuple([0] * M): 1}
    eqs = [Fraction(1)]
    for q in range(1, q_max + 1):
        nxt = {}
        for m1, v1 in cur.items():
            for m2, v2 in Rk_i.items():
                nm = tuple(a + b for a, b in zip(m1, m2))
                nxt[nm] = nxt.get(nm, 0) + v1 * v2
        cur = nxt
        by_B = {}
        for mon, v in cur.items():
            B = sum((b + 1) * r for b, r in enumerate(mon))
            pe = 1
            for r in mon:
                pe *= FACS[r]
            by_B[B] = by_B.get(B, 0) + v * pe * Gk[mon]
        tot = sum(Fraction(fk1 * num, FACS[k - 1 + 2 * B]) for B, num in by_B.items())
        eqs.append(tot / (lcm_d ** q))
    return eqs


def verify_weighted_sos(target_poly, sos_raw):
    """Verify target_poly(t) == sum_j w_j * (h_j(t))^2 identically in Q[t], with every w_j > 0."""
    deg = len(target_poly) - 1
    assert deg % 2 == 0
    m = deg // 2
    accum = [Fraction(0)] * (deg + 1)
    for w_pair, h_pairs in sos_raw:
        w = mk_frac(w_pair)
        assert w > 0, f"SOS weight not strictly positive: {w}"
        assert len(h_pairs) <= m + 1
        h = [mk_frac(hp) for hp in h_pairs]
        for i, hi in enumerate(h):
            for j, hj in enumerate(h):
                accum[i + j] += w * hi * hj
    assert accum == target_poly, f"SOS identity mismatch! diff={[a - b for a, b in zip(accum, target_poly)]}"


def monomial_to_bernstein(c_list):
    """Exact rational change of basis from sum_r c_r t^r to sum_j beta_j C(deg, j) t^j (1-t)^(deg-j)."""
    deg = len(c_list) - 1
    beta = [Fraction(0)] * (deg + 1)
    for j in range(deg + 1):
        val = Fraction(0)
        for r in range(j + 1):
            val += c_list[r] * Fraction(comb(j, r), comb(deg, r))
        beta[j] = val
    return beta


def verify_tier(tier, red_mode=None):
    name = tier["name"]
    D = tier["D"]
    R = (D - 1) // 2
    deg_Q = R - 1

    if tier["c_direct"] is not None:
        c = [mk_frac(p) for p in tier["c_direct"]]
        beta_norm = monomial_to_bernstein(c)
        E_odd_un = Fraction(1)
    else:
        beta_int = list(tier["beta_int"])
        if red_mode == "bad_bernstein" and name == "P13_SOS_ZERO_K13":
            beta_int[1] = -beta_int[1]
        c_un = [Fraction(0)] * R
        for j in range(R):
            for i in range(R - j):
                c_un[j + i] += Fraction(beta_int[j] * comb(deg_Q, j) * comb(deg_Q - j, i) * ((-1) ** i))
        E_odd_un = sum((2 * i + 3) * c_un[i] for i in range(R))
        assert E_odd_un > 0
        c = [x / E_odd_un for x in c_un]
        beta_norm = [Fraction(b, E_odd_un) for b in beta_int]

    for j, bj in enumerate(beta_norm):
        assert bj > 0, f"[{name}] Bernstein coeff beta[{j}] = {bj} not > 0!"
    c_chk = [Fraction(0)] * R
    for j in range(R):
        for i in range(R - j):
            c_chk[j + i] += beta_norm[j] * comb(deg_Q, j) * comb(deg_Q - j, i) * ((-1) ** i)
    assert c_chk == c, f"[{name}] Bernstein-to-monomial mismatch!"

    E_odd = sum((2 * i + 3) * c[i] for i in range(R))
    assert E_odd == 1, f"[{name}] E_odd != 1: {E_odd}"
    P0 = sum(c)
    assert P0 == beta_norm[-1] and P0 > 0

    moms = {}
    moms[3] = exact_moments_k3(c, D, int(tier["env_map"]["3"]))
    for k in range(5, D, 2):
        moms[k] = exact_moments_general(k, c, D, int(tier["env_map"][str(k)]))
    cD_exact = Fraction(2 ** (D - 1), FACS[D - 1]) * c[-1]

    sum_rule = P0 + sum(moms[k][1] for k in moms) + (
        Fraction(0) if (red_mode == "bad_sum_rule" and name == "P13_SOS_ZERO_K13") else cD_exact
    )
    assert sum_rule == 1, f"[{name}] Finite conservation sum rule failed: {sum_rule} != 1"

    per_k_out = {}
    C_odd_ub = ceil_rat(cD_exact, 10 ** 8) if cD_exact > 0 else Fraction(0)
    for k in sorted(moms.keys()):
        w = tier["witnesses"][str(k)]
        de = w["deg"]
        phi = [mk_frac(p) for p in w["phi"]]
        assert len(phi) == de + 1
        if red_mode == "bad_sos_pos" and name == "P15_QUARTIC_ONLY_SOS" and k == 3:
            phi[0] -= Fraction(1, 1000)
        verify_weighted_sos(phi, w["sos_pos"])
        phi_m = list(phi)
        phi_m[1] -= Fraction(1)
        if red_mode == "bad_sos_sub" and name == "P15_QUARTIC_ONLY_SOS" and k == 5:
            phi_m[1] += Fraction(1, 1000)
        verify_weighted_sos(phi_m, w["sos_sub"])
        Uk = sum(a * m for a, m in zip(phi, moms[k][: de + 1]))
        assert Uk >= 0
        for t_int in range(-2, de - 1):
            t_fr = Fraction(t_int)
            val_p = sum(phi[j] * (t_fr ** j) for j in range(de + 1))
            assert val_p >= 0 and val_p >= t_fr
        Uk_ub = ceil_rat(Uk, 10 ** 8)
        C_odd_ub += Uk_ub
        per_k_out[str(k)] = {
            "sos_deg": de,
            "num_squares_pos": len(w["sos_pos"]),
            "num_squares_sub": len(w["sos_sub"]),
            "S_k_exact": fpair(moms[k][1]),
            "U_k_ub": fpair(Uk_ub),
            "U_k_dec6": fmt_dec6(Uk_ub),
        }

    per_k_out[str(D)] = {
        "sos_deg": 0,
        "exact_constant": fpair(cD_exact),
        "U_k_ub": fpair(ceil_rat(cD_exact, 10 ** 8) if cD_exact > 0 else Fraction(0)),
        "note": "IDENTICALLY ZERO (c_D < 0)" if cD_exact <= 0 else "exact constant on Delta_D",
    }

    assert C_odd_ub < Fraction(1, 2), f"[{name}] Failed parity break: C_odd_ub = {C_odd_ub}"
    M_crit_lb = Fraction(1) / C_odd_ub
    a1_M2_lb = (Fraction(1) - 2 * C_odd_ub) / P0

    gates = {
        "P13_SOS_ZERO_K13": Fraction(202, 100),
        "P15_QUARTIC_ONLY_SOS": Fraction(2055, 1000),
        "P15_NACRE_0D_UPGRADE": Fraction(2095, 1000),
        "P19_SOS_RECORD": Fraction(222, 100),
    }
    gate = gates[name]
    if red_mode == "overshoot_M" and name == "P19_SOS_RECORD":
        gate = Fraction(230, 100)
    assert M_crit_lb > gate, f"[{name}] M_crit_lb {fmt_dec6(M_crit_lb)} <= gate {gate}"
    assert a1_M2_lb > 0

    return {
        "name": name,
        "degree": D,
        "zero_tail_from_k": D if cD_exact <= 0 else D + 2,
        "E_odd_unnormalized": str(E_odd_un),
        "P0": fpair(P0),
        "min_bernstein_coeff": fpair(min(beta_norm)),
        "c_top": fpair(c[-1]),
        "per_k": per_k_out,
        "C_odd_exact_ub": fpair(C_odd_ub),
        "C_odd_ub_dec6": fmt_dec6(C_odd_ub),
        "M_crit_lb": fpair(M_crit_lb),
        "M_crit_lb_dec6": fmt_dec6(M_crit_lb),
        "a1_M2_lb": fpair(a1_M2_lb),
        "a1_M2_lb_dec6": fmt_dec6(a1_M2_lb),
    }


def run_all(red_mode=None):
    t0 = time.time()
    results = []
    for tier in WITNESS_TIERS:
        results.append(verify_tier(tier, red_mode=red_mode))
    elapsed = int(time.time() - t0)
    return {
        "schema": "r32_odd_power_global_sos_cert_v1",
        "method": "100% stdlib-only ZERO-FLOAT, ZERO-ISQRT, ZERO-INTEGRATION, ZERO-GRID, ZERO-PI, ZERO-LOG2, ZERO-TAIL Pure-Rational Global-SOS (Magron-Safey El Din-Schweighofer 2019) + Exact Liouville (1839) Dirichlet Moments",
        "provenance": "[100% Pure Rational Algebra (python3 -I, zero float, zero isqrt, zero pi, zero log 2, zero integration) + Liouville (1839) + Magron-Safey El Din-Schweighofer (2019) | Full reference even-Omega simplex (t = inf, ZERO cosines, ZERO S_(2m), ZERO Type II, ZERO rough cut), conditional on E[R_P^(even)] <= E_ref[R_P^(even)]; fixed-shift +2 evaluation remains open.]",
        "elapsed_s": elapsed,
        "tiers": results,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--json", default="r32_odd_power_global_sos_cert.json")
    ap.add_argument(
        "--red",
        nargs="?",
        const="ALL",
        choices=["ALL", "bad_bernstein", "bad_sos_pos", "bad_sos_sub", "bad_sum_rule", "overshoot_M"],
    )
    args = ap.parse_args()

    if args.red is not None:
        modes = (
            ["bad_bernstein", "bad_sos_pos", "bad_sos_sub", "bad_sum_rule", "overshoot_M"]
            if args.red == "ALL"
            else [args.red]
        )
        for mode in modes:
            failed = False
            try:
                run_all(red_mode=mode)
            except AssertionError as exc:
                failed = True
                print(f"[RED {mode}] REJECTED AS EXPECTED: {exc}")
            assert failed, f"RED control {mode} unexpectedly passed!"
        print(f"ALL {len(modes)}/{len(modes)} ADVERSARIAL RED CONTROLS REJECTED (exiting rc=1 as red witness).")
        sys.exit(1)

    out = run_all(red_mode=None)
    print("=== 100% ZERO-INTEGRATION PURE-RATIONAL GLOBAL-SOS CONTINUUM PARITY BREAK ===")
    print(f"Elapsed: {out['elapsed_s']}s (ZERO float, ZERO isqrt, ZERO pi, ZERO log 2, ZERO grids!)")
    for r in out["tiers"]:
        print(
            f"  {r['name']:22s} | D={r['degree']:2d} (zero k>={r['zero_tail_from_k']:2d}) | "
            f"C_odd<={r['C_odd_ub_dec6']} ({r['C_odd_exact_ub']['str']}) | "
            f"M>={r['M_crit_lb_dec6']} ({r['M_crit_lb']['str']}) | a_1(2)>={r['a1_M2_lb_dec6']}"
        )
    if args.write:
        with open(args.json, "w", encoding="ascii") as f:
            json.dump(out, f, indent=2, sort_keys=True)
            f.write("\n")
        print(f"Wrote exact rational JSON: {args.json}")


if __name__ == "__main__":
    main()
