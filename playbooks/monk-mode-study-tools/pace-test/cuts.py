"""Two shot lists for the same story. cam keys: [time, x, y, zoom, ease]. join = how the shot ARRIVES."""
import json
LT,LB=946,0
A=[ # measured on their four most viewed films: long holds, half locked, 1 %/s pushes, fades through black between years, cuts inside a year
 dict(scene='card',dur=3.5,join='fade',cam=[[0,960,540,1]],lines=[['He promised her one song.',.4,2.95,490,0],['He had all the time in the world.',1.5,2.95,572,1]]),
 dict(scene='y1',dur=5.0,join='fade',tag='YEAR 1',cam=[[0,940,560,1],[5,930,566,1.05]],o=dict(stop=2.6,girlTalk=[3.0,3.6]),say=[['play the rest!',3.0,4.8,560,668,1]]),
 dict(scene='y1',dur=2.4,join='cut',tag='YEAR 1',cam=[[0,960,540,2.3]],o=dict(stop=-1,manTalk=[.5,.9]),say=[['tomorrow.',.5,2.2,1142,428,-1]]),
 dict(scene='y1',dur=2.0,join='cut',tag='YEAR 1',cam=[[0,640,752,2.5]],o=dict(stop=-1,girl='smile')),
 dict(scene='y6',dur=5.2,join='fade',tag='YEAR 6',cam=[[0,1010,560,1],[5.2,1000,564,1.05]],o=dict(girlTalk=[1.1,1.8],manTalk=[3.0,3.4]),say=[['is it tomorrow?',1.1,2.8,400,470,-1],['tomorrow.',3.0,4.8,1610,352,-1]]),
 dict(scene='y6',dur=1.9,join='cut',tag='YEAR 6',cam=[[0,600,640,2.1]],o={}),
 dict(scene='y14',dur=5.6,join='fade',tag='YEAR 14',cam=[[0,900,560,1],[5.6,890,568,1.06]],lines=[['One day, she stopped asking.',2.9,5.0,LT,0]]),
 dict(scene='y14',dur=1.7,join='cut',tag='YEAR 14',cam=[[0,1085,552,2.45]],o=dict(up=1,man='flat',look=[-.2,.1]),speed=1,t0=3),
 dict(scene='wipe',dur=3.0,join='cut',tag='YEAR 14',cam=[[0,610,690,2.1]]),
 dict(scene='again',dur=7.2,join='cut',tag='YEAR 14',out=1,cam=[[0,960,590,1.7],[1.5,960,590,1.72],[2.7,900,560,1,'io'],[7.2,890,566,1.045]],o=dict(door=3.2,say=4.3),say=[["it's tomorrow.",4.3,6.6,410,462,-1]]),
]
B=[ # Rick's Clips pace: a new view every ~2 s, camera never still, fast pushes, short cross-fades, two flying moves, no black
 dict(scene='y1',dur=2.5,join='cut',tag='YEAR 1',cam=[[0,985,585,1.88],[.7,982,583,2.0],[1.4,930,600,1.0,'io'],[2.5,925,608,1.09]],o=dict(stop=1.9),lines=[['He promised her one song.',.1,2.2,LT,0]]),
 dict(scene='y1',dur=1.8,join='xf',tag='YEAR 1',cam=[[0,650,770,1.9],[.35,648,764,1.95],[.95,640,752,2.32,'io'],[1.8,640,750,2.48]],o=dict(stop=-1,girlTalk=[.25,.8]),say=[['play the rest!',.25,1.6,560,668,1]]),
 dict(scene='y1',dur=1.7,join='xf',tag='YEAR 1',cam=[[0,975,560,1.8],[.3,972,558,1.85],[.9,960,540,2.22,'io'],[1.7,958,538,2.36]],o=dict(stop=-1,manTalk=[.3,.7]),say=[['tomorrow.',.3,1.5,1142,428,-1]]),
 dict(scene='y6',dur=2.5,join='xf',tag='YEAR 6',cam=[[0,1500,600,1.5],[.2,1480,600,1.5],[1.2,420,640,1.75,'io'],[2.5,410,640,1.95]],o=dict(girlTalk=[1.1,1.7]),say=[['is it tomorrow?',1.15,2.35,400,470,-1]]),
 dict(scene='y6',dur=1.7,join='xf',tag='YEAR 6',cam=[[0,1560,590,1.6],[.3,1558,588,1.65],[.9,1550,560,2.0,'io'],[1.7,1550,556,2.14]],o=dict(manTalk=[.3,.7]),say=[['tomorrow.',.3,1.5,1700,440,-1]]),
 dict(scene='y6',dur=1.5,join='xf',tag='YEAR 6',cam=[[0,590,600,1.7],[.3,592,604,1.75],[.9,600,640,2.15,'io'],[1.5,602,642,2.27]]),
 dict(scene='y14',dur=2.4,join='xf',tag='YEAR 14',speed=1.5,cam=[[0,560,620,1.5],[.7,570,618,1.58],[1.5,890,560,1.02,'io'],[2.4,895,566,1.1]],lines=[['One day, she stopped asking.',.6,2.2,LT,0]]),
 dict(scene='y14',dur=1.3,join='xf',tag='YEAR 14',cam=[[0,1096,560,2.2],[.6,1088,552,2.42,'io'],[1.3,1086,550,2.52]],o=dict(up=1,man='flat',look=[-.2,.1]),t0=3),
 dict(scene='wipe',dur=2.0,join='xf',tag='YEAR 14',speed=1.3,cam=[[0,620,660,1.7],[.3,618,664,1.75],[.95,610,690,2.15,'io'],[2.0,608,692,2.34]]),
 dict(scene='again',dur=4.8,join='xf',tag='YEAR 14',speed=1.45,cam=[[0,975,588,1.86],[.6,972,586,1.96],[1.3,900,560,1.0,'io'],[2.4,880,566,1.1],[3.2,430,620,1.75,'io'],[4.8,420,618,1.98]],o=dict(door=2.7,say=4.4),say=[["it's tomorrow.",3.0,4.7,410,462,-1]]),
]
for n,c in (('A',A),('B',B)):
    json.dump(c,open(f'cut{n}.json','w')); d=[x['dur'] for x in c]; print(n,'length',round(sum(d),1),'views',len(d),'median',sorted(d)[len(d)//2])
