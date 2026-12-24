import json,re
plan=json.load(open('/home/user/manim/age-course/plan.json')); L={l['lesson']:l for l in plan}
# key | title | shelf | math/physics | cover lesson | subtitle | lessons
T='''counting|Counting and Numbers|kids|Math|5.1|From one duck to ten million|3:1,2,11,13;4:1,2,3,4,7;5:1,2,3,4,13;6:1,2,14;7:1;8:1,2,3,17;9:1,2,3,4,7,35;10:1,3,4;11:1,3,4,5,8,9;12:1,2
sums|Adding, Taking Away, Times and Sharing|kids|Math|6.11|Sums, times tables and division|4:10,11,14,15;5:6,7,9,10,12,15,16;6:3,4,6,7,9,10,11,13;7:2,3,4,7,8,10,11,29;8:5,6,8,9,12,13,33;9:8,11;10:2,12,13,35;11:11
fractions|Fractions, Decimals, Percentages and Ratio|kids|Math|6.16|From half a strip to percentage change|5:18;6:16,17;7:13,14,16,17;8:16,18,19;9:12,13,16,17,19;10:7,8,9,14,16,17;11:21,22,23;12:3,4,7,8
shapes|Shapes, Patterns and Angles|kids|Math|8.26|From round and pointy to pi|3:6,7,9,15;4:17;5:19;6:25,26,29;7:19,20,22,28;8:21,22,25,26,28,29,30;9:20,21,24,25,26,31;10:24,26,27,28,30;11:26,27,30;12:23,24,25,26,29,30
measuring|Measuring, Time and Money|kids|Math|6.22|Clocks, coins, metres and litres|3:4;4:8,19;5:21,22,24,25;6:19,20,22,23;7:23,25;9:29,30
data|Graphs, Averages and Chance|kids|Math|7.26|Picture graphs to probability|6:28;7:26;8:32;9:33;10:31,32;11:31,32,35;12:36,37,38,39
algebra1|First Algebra|kids|Math|11.14|When letters stand for numbers|10:20,21,23;11:12,13,14,17,18,36;12:10,11,17,18,19
forces1|Forces and Motion for Kids|kids|Physics|9.23|Push, pull, float, roll and fall|3:3,5,8,10;4:5,6,9;5:11,14;6:8,12,27,30;7:12,21;9:14,15,18,22,23;10:33,34;11:6,7,10,15,16,37;12:5,6,9
light1|Light, Shadows and Sound|kids|Physics|10.15|Mirrors, rainbows and echoes|3:12,14;4:13;5:23;6:15,18,24;7:5,6,9,27;8:14,15,20;10:5,6,10,11,15;11:28,29;12:33,34,35
electric1|Magnets and Electricity for Kids|kids|Physics|7.15|From a first magnet to Ohm's law|4:16;7:15,18,24;8:23,24,27,31;10:18,19,22;12:12,13,14,15,16,27,28,40
materials|Materials, Heat and Energy|kids|Physics|8.4|Solids, liquids, gases and more|3:16;4:12,18,20;5:5,8;6:5,21;8:4,7,10,11;9:27,28,32;10:25,29;11:19,20,24,25;12:20,21,22,31,32
space1|Earth, Moon and Planets|kids|Physics|9.10|Day and night, seasons, the solar system|5:17,20;9:5,6,9,10;11:33,34
tests|Be a Scientist|kids|Physics|5.26|Guess, test, measure, tell|5:26;7:30;8:34;9:34;10:36;11:2,38
algebra2|Algebra, Powers and Graphs|teens|Math|14.19|Indices, quadratics, functions, logarithms|13:1,2,14,15,16,17,18,22,23,24,42;14:2,8,9,10,16,17,18,19,25,26,27;15:3,4,10,11,17,18,27,33;16:3,6,23,24,28;17:4,21
geometry2|Geometry and Trigonometry|teens|Math|13.6|Pythagoras to trig identities|13:6,7,8,9,10,29,30,31,32,33;14:31,32,33,39,40;15:9,25,26,35,36,37;16:7,8,9,29
calculus|Calculus, Step by Step|teens|Math|16.20|From a first gradient to Fourier|15:19,20;16:12,13,14,15,19,20;17:1,2,5,6,10,11,12,13,31,32,48,50;18:1,2,3,4,9,16,17,19,20
statistics|Probability and Statistics|teens|Math|16.44|Tree diagrams to hypothesis tests|13:36,37;14:41,42;15:38,39,40;16:42,43,44,45;17:46,47;18:33
vectors|Vectors, Matrices, Complex Numbers and Proof|teens|Math|17.26|The step up to university math|13:43;14:5;15:34,41,42;16:2,41;17:26,27,28,29,30;18:5,6,7,40,42
mechanics|Forces, Motion and Energy|teens|Physics|16.5|Newton's laws to the Lagrangian|13:3,4,5,11,12,13;14:4,6,7,11,12,13,14,15,20,21,22,23,24,28,29,30;16:4,5,10,11,16,17,18,21,22;17:3,14,15,16;18:8,10,11,12,13,14,15
heat2|Heat, Gases, Pressure and Materials|teens|Physics|17.34|Hydraulics, engines and entropy|13:19,20,21,38,39;14:34,35,36,37,38;16:25,26,27;17:33,34,35,36,37,49;18:34,35
electric2|Electricity and Magnetism|teens|Physics|17.22|Circuits, fields, Maxwell's equations|13:25,26;15:12,13,14,15,16,21,22,23,24;16:37,38,39,40;17:17,18,19,20,22,23,24,25;18:21,22,36
waves2|Waves, Light and Sound|teens|Physics|16.34|Lenses, interference, standing waves|13:27,28,34,35;15:1,2,5,6,7,8;16:30,31,32,33,34,35,36;18:18
quantum|Atoms, Particles and Quantum Physics|teens|Physics|18.32|Radioactivity to the hydrogen atom|15:28,29,30,31,32;16:46,47;17:38,39,40,41,42,43;18:27,28,29,30,31,32,37
space2|Stars, Gravity and Relativity|teens|Physics|17.7|Orbits, black bodies, curved spacetime|13:40,41;15:43,44;17:7,8,9,44,45;18:23,24,25,26,38
thinking|Think Like a Physicist|teens|Physics|18.39|Units, errors, models, open questions|14:1,3;15:45;16:1,48;17:51;18:39,41,43,44'''
topics=[]
for r in T.splitlines():
    k,t,sh,sub,cov,s,ls=r.split('|'); ids=[f"{a}.{n}" for p in ls.split(';') for a,ns in [p.split(':')] for n in ns.split(',')]
    topics.append(dict(key=k,title=t,shelf=sh,subject=sub,cover=cov,sub=s,ids=ids))
agecov={3:'3.1',4:'4.7',5:'5.9',6:'6.10',7:'7.6',8:'8.23',9:'9.6',10:'10.22',11:'11.7',12:'12.27',13:'13.41',14:'14.22',15:'15.1',16:'16.12',17:'17.8',18:'18.26'}
if __name__=='__main__':
    from collections import Counter
    c=Counter(i for t in topics for i in t['ids']); print(len(c),[i for i in L if c[i]!=1],[i for i in c if i not in L])
    for t in topics:
        a=[int(i.split('.')[0]) for i in t['ids']]; bad=[i for i in t['ids'] if L[i]['subject']!=t['subject']] if True else 0
        print(t['key'],len(a),min(a),max(a),'KIDSBAD' if (t['shelf']=='kids')!=(max(a)<13) or (t['shelf']=='teens')!=(min(a)>12) else '','other subject:',bad)
