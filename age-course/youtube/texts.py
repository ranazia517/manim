"""Titles and descriptions of the 41 YouTube playlists, written to playlists.json (frames for the covers come from the videos)."""
from groups import *
import openpyxl
D={}
for r in list(openpyxl.load_workbook('/home/user/up/age-course-record.xlsx',read_only=True)['Lessons'].iter_rows(values_only=True))[1:]:
    v=r[4]; D[str(r[0])]=v.total_seconds() if hasattr(v,'total_seconds') else v.hour*3600+v.minute*60+v.second
# trust lesson ids, not float-looking cells
assert set(D)==set(L),(set(L)-set(D))
PL=json.load(open('/mnt/project-files/course-upload-tools/age-playlists.json'))
url=lambda i:'https://www.youtube.com/playlist?list='+i
name={int(l['lesson'].split('.')[0]):l['module'].split(': ',1)[1] for l in plan}
def school(a): return {3:'Preschool',4:'Reception, Pre-K',5:'Year 1, Kindergarten',18:'After school'}.get(a) or f'Year {a-4}, Grade {a-5}'
A={3:('Counting to five, big and small, round and pointy, patterns.','Pushing and pulling, floating and sinking, light and dark, loud and quiet, hot and cold.'),
4:('Counting to ten, zero, one more and one less, sharing, first adding and taking away, shapes.','Falling things, heavy and light, shadows, magnets, bouncy and stretchy things, water.'),
5:('Tens and ones, counting to 100, adding and taking away, doubles and halves, clocks and coins.','Materials, pushes and twists, the seasons, sun, moon and stars, sounds, fair tests.'),
6:('Place value to 100, two-digit sums, the 2, 5 and 10 times tables, fractions of a strip, telling time, money.','Bending and stretching, friction, light and shadows, thermometers, sound, balance, wind.'),
7:('Numbers to 1,000, column sums, the 3, 4 and 8 times tables, tenths, right angles, bar charts.','How we see, shadows, mirrors, magnets and compasses, friction, staying safe in the sun.'),
8:('All the times tables, short multiplication and division, decimals, area, angles, coordinates.','Solids, liquids and gases, the water cycle, sound, simple circuits, electrical safety.'),
9:('Numbers to a million, primes, long multiplication, percentages, measuring angles, volume.','The round Earth, day and night, the planets, gravity, air and water resistance, levers and gears.'),
10:('Fractions, long division, ratio, first algebra, area of triangles, circles, pie charts.','Light rays and rainbows, circuit symbols, series and parallel, energy, floating, speed.'),
11:('Negative numbers, prime factors, expressions and equations, sequences, averages, probability.','Forces with size and direction, weight and mass, particles, gas pressure, sound waves, the seasons.'),
12:('Powers, ratio, percentage change, straight-line graphs, equations, circles, prisms.','Pressure, moments, springs, current, voltage and resistance, heat, magnetic fields, density, colour.'),
13:('Indices, Pythagoras, sine and cosine, simultaneous equations, quadratics, transformations, proof.','Acceleration, work and power, pressure in liquids, motors, waves, the eye, stars and galaxies.'),
14:('Surds, the quadratic formula, vectors, circle theorems, sine and cosine rules, box plots.',"Newton's three laws, momentum, energy, stability, hydraulics, heat capacity, gas laws."),
15:('Functions, logarithms, trig graphs, gradient and area under a curve, matrices, 3D trig, conditional probability.','Waves, lenses, circuits, fields, induction, radioactivity, fission and fusion, the life of a star.'),
16:('Derivatives and integrals, trig identities, e and logarithms, series, 3D vectors, hypothesis tests.','Projectiles, momentum, materials, standing waves, interference, circuits with internal resistance, particles.'),
17:('Integration methods, differential equations, complex numbers, matrices, induction, the normal distribution.','Circular motion, gravity, oscillations, capacitors, thermodynamics, photons, nuclear physics, the expanding universe.'),
18:('Limits, many variables, eigenvectors, Fourier, vector calculus, groups, what cannot be proved.',"The Lagrangian, Maxwell's equations, relativity, quantum physics, entropy, chaos, open questions.")}
MADE='The pictures are animated with code. The voices are computer-generated.'
def dur(ids):
    m=round(sum(D[i] for i in ids)/60); return f'{m} minutes' if m<100 else f'about {m/60:.1f} hours'.replace('.0 ',' ')
def age(a):
    ids=[i for i in L if i.startswith(f'{a}.')]; s=school(a)
    title=f'Age {a} Math and Physics ({s}) | {name[a][0].upper()+name[a][1:]}'
    who={3:'For three-year-olds, together with a grown-up.',4:'For four-year-olds, together with a grown-up.',18:'For the year before university, and for anyone starting physics, math or engineering.'}.get(a) or f'For age {a}: {s.replace(", "," in the UK, ")} in the US.'
    if a in(5,): who='For age 5: Year 1 in the UK, Kindergarten in the US.'
    tip=('How to watch: one video at a time, then try the idea with real things. Each description has something to do away from the screen.' if a<6 else
         'How to watch: in order, one or two a day. Each lesson uses the ones before it.' )
    if a>8: tip+=' Every video ends with a "Your turn" question, so pause and try it first.'
    nav=[]
    if a>3: nav.append(f'Too hard? Start with age {a-1}: {url(PL[str(a-1)])}')
    if a<18: nav.append(f'Finished? Go on to age {a+1}: {url(PL[str(a+1)])}')
    d=f'{who}\n{len(ids)} short lessons in order, {dur(ids)} in all.\n\nMath: {A[a][0]}\n\nPhysics: {A[a][1]}\n\n{tip}\n\n'+'\n'.join(nav)+f'\n\nPart of a course in math and physics that grows with the child, with one playlist for every year of age from 3 to 18.\n\n{MADE}'
    return dict(kind='age',age=a,title=title,description=d,count=len(ids),length=dur(ids),ids=ids,cover=f'age-covers/age-{a}.png',id=PL[str(a)],kids=a<13)
def topic(t):
    a=[int(i.split('.')[0]) for i in t['ids']]; lo,hi=min(a),max(a)
    first,last=L[t['ids'][0]]['title'],L[t['ids'][-1]]['title']
    ti=f"{t['title']} | {t['subject']}, ages {lo} to {hi}"
    others=f'This list follows one topic through the years, from "{first}" at age {lo} to "{last}" at age {hi}. Start at the age that feels easy and go on from there.'
    d=f"{t['sub']}. {len(a)} short lessons, {dur(t['ids'])} in all.\n\n{others}\n\nEvery lesson is also in the playlist for its year of age, together with the rest of that year's math and physics.\n\n{MADE}"
    return dict(kind='topic',key=t['key'],title=ti,description=d,count=len(a),length=dur(t['ids']),ids=t['ids'],cover=f"topic-covers/{t['key']}.png",kids=hi<13,shelf=t['shelf'],lo=lo,hi=hi,name=t['title'],sub=t['sub'],subject=t['subject'])
ALL=[age(a) for a in range(3,19)]+[topic(t) for t in topics]
json.dump(ALL,open('playlists.json','w'),indent=1,ensure_ascii=False)
if __name__=='__main__':
    for p in ALL:
        assert len(p['title'])<=150 and len(p['description'])<=5000; print(len(p['title']),p['title'],'|',p['count'],p['length'])
    print(ALL[4]['description'],'\n---\n',ALL[25]['description'])
