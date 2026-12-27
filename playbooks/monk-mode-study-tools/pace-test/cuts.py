"""Two shot lists for the same story. cam keys: [time, x, y, zoom, ease]. join = how the shot ARRIVES."""
import json
LT,LB=946,0
A=[ # measured on their four most viewed films: long holds, half locked, 1 %/s pushes, fades through black between years, cuts inside a year
 dict(scene='card',dur=4.8,join='fade',cam=[[0,960,540,1]],lines=[['He promised her one song.',.4,4.2,490,0],['He had all the time in the world.',1.4,4.2,572,1]]),
 dict(scene='y1',dur=5.0,join='fade',tag='YEAR 1',cam=[[0,940,560,1],[5,930,566,1.05]],o=dict(stop=2.6,girlTalk=[3.0,3.6]),say=[['play the rest!',3.0,4.8,560,668,1]]),
 dict(scene='y1',dur=2.4,join='cut',tag='YEAR 1',cam=[[0,1010,492,2.3]],o=dict(stop=-1,noGirl=1,manTalk=[.5,.9]),say=[['tomorrow.',.5,2.2,1165,436,-1,1052,504]]),
 dict(scene='y1',dur=2.0,join='cut',tag='YEAR 1',cam=[[0,640,752,2.5]],o=dict(stop=-1,girl='smile')),
 dict(scene='y6',dur=5.2,join='fade',tag='YEAR 6',cam=[[0,1010,560,1],[5.2,1000,564,1.05]],o=dict(girlTalk=[1.1,1.8],manTalk=[3.0,3.4]),say=[['is it tomorrow?',1.1,2.8,400,470,-1],['tomorrow.',3.0,4.8,1610,352,-1]]),
 dict(scene='y6',dur=1.9,join='cut',tag='YEAR 6',cam=[[0,600,640,2.1]],o=dict(sadAt=-1)),
 dict(scene='y14',dur=6.3,t0=-.7,join='fade',tag='YEAR 14',cam=[[0,900,560,1],[6.3,890,568,1.065]],lines=[['One day, she stopped asking.',3.8,5.9,LT,0]]),
 dict(scene='y14',dur=1.7,join='cut',tag='YEAR 14',cam=[[0,1085,552,2.45]],o=dict(up=1,man='flat',look=[-.2,.1]),speed=1,t0=3),
 dict(scene='wipe',dur=3.0,join='cut',tag='YEAR 14',cam=[[0,610,690,2.1]]),
 dict(scene='again',dur=9.4,join='cut',tag='YEAR 14',out=1,cam=[[0,960,590,1.7],[1.1,960,590,1.715],[3.8,900,560,1,'io'],[9.4,890,566,1.055]],o=dict(door=3.9,say=5.0,last=7.15),say=[["it's tomorrow.",5.0,8.0,350,420,-1]]),
]
B=[ # Rick's Clips pace: a new view every ~2 s, camera never still, fast pushes, short cross-fades, two flying moves, no black
 dict(scene='y1',dur=2.5,join='cut',tag='YEAR 1',cam=[[0,985,586,1.74],[.7,982,586,1.82],[1.4,930,600,1.0,'io'],[2.5,925,608,1.09]],o=dict(stop=1.9),lines=[['He promised her one song.',.1,2.2,LT,0]]),
 dict(scene='y1',dur=1.8,join='xf',tag='YEAR 1',cam=[[0,650,770,1.9],[.35,648,764,1.95],[.95,640,752,2.32,'io'],[1.8,640,750,2.48]],o=dict(stop=-1,girlTalk=[.25,.8]),say=[['play the rest!',.25,1.6,560,668,1]]),
 dict(scene='y1',dur=1.7,join='xf',tag='YEAR 1',cam=[[0,1120,516,2.05],[.3,1118,515,2.09],[.9,1060,500,2.3,'io'],[1.7,1058,498,2.44]],o=dict(stop=-1,noGirl=1,manTalk=[.3,.7]),say=[['tomorrow.',.3,1.5,1165,436,-1,1052,504]]),
 dict(scene='y6',dur=2.5,join='xf',tag='YEAR 6',cam=[[0,1500,600,1.5],[.2,1480,600,1.5],[1.2,420,640,1.75,'io'],[2.5,410,640,1.95]],o=dict(girlTalk=[1.1,1.7]),say=[['is it tomorrow?',1.15,2.35,400,470,-1]]),
 dict(scene='y6',dur=1.7,join='xf',tag='YEAR 6',cam=[[0,1560,590,1.6],[.3,1558,588,1.65],[.9,1550,560,2.0,'io'],[1.7,1550,556,2.14]],o=dict(manTalk=[.3,.7]),say=[['tomorrow.',.3,1.5,1735,436,-1,1632,506]]),
 dict(scene='y6',dur=1.5,join='xf',tag='YEAR 6',cam=[[0,590,600,1.7],[.3,592,604,1.75],[.9,600,640,2.15,'io'],[1.5,602,642,2.27]],o=dict(sadAt=.4)),
 dict(scene='y14',dur=3.0,join='xf',tag='YEAR 14',speed=1.5,cam=[[0,560,620,1.5],[1.15,575,618,1.62],[1.95,890,560,1.02,'io'],[3.0,895,566,1.11]],lines=[['One day, she stopped asking.',1.25,2.8,LT,0]]),
 dict(scene='y14',dur=1.3,join='xf',tag='YEAR 14',cam=[[0,1096,560,2.2],[.6,1088,552,2.42,'io'],[1.3,1086,550,2.52]],o=dict(up=1,man='flat',look=[-.2,.1]),t0=3),
 dict(scene='wipe',dur=2.0,join='xf',tag='YEAR 14',speed=1.3,cam=[[0,620,660,1.7],[.3,618,664,1.75],[.95,610,690,2.15,'io'],[2.0,608,692,2.34]]),
 dict(scene='again',dur=6.0,join='xf',tag='YEAR 14',speed=1.45,cam=[[0,975,586,1.74],[.6,972,586,1.82],[1.3,900,560,1.0,'io'],[2.4,880,566,1.1],[3.2,650,600,1.42,'io'],[4.3,646,600,1.51],[5.1,720,588,1.3,'io'],[6.0,722,586,1.36]],o=dict(door=2.7,say=4.4,last=6.4),say=[["it's tomorrow.",3.0,6.4,350,420,-1]]),
]
for n,c in (('A',A),('B',B)):
    json.dump(c,open(f'cut{n}.json','w')); d=[x['dur'] for x in c]; print(n,'length',round(sum(d),1),'views',len(d),'median',sorted(d)[len(d)//2])
