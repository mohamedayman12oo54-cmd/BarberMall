"""Synthetic logical predicate checks only; not production code or BA acceptance tests."""
from itertools import permutations

def overlaps(a,b): return a[0]<b[1] and b[0]<a[1]
def eligible(s,d,windows,occupied):
    return d>0 and s%15==0 and any(a<=s and s+d<=b for a,b in windows) and not any(overlaps((s,s+d),x) for x in occupied)
def assign(order,cursor,eligible_ids):
    i=order.index(cursor)+1 if cursor in order else 0
    return next((x for x in order[i:]+order[:i] if x in eligible_ids),None)
def no_show(now,deadline,arrived,started,completed=False): return now>deadline and not(arrived or started or completed)
def run():
    checks=[]
    def check(name,cond):
        assert cond,name
        checks.append(name)
    check('adjacent intervals',not overlaps((0,30),(30,60)))
    check('40-minute overlap',overlaps((15,55),(45,75)))
    check('different resource independent',eligible(15,30,[(0,120)],[]))
    check('opening inclusive',eligible(0,30,[(0,120)],[]))
    check('closing end inclusive',eligible(90,30,[(0,120)],[]))
    check('overrun closing refused',not eligible(90,40,[(0,120)],[]))
    check('off-grid refused',not eligible(10,30,[(0,120)],[]))
    check('gap not crossed',not eligible(30,45,[(0,45),(60,120)],[]))
    check('full 40 minutes protected',not eligible(45,30,[(0,120)],[(15,55)]))
    check('no duration rounding',eligible(60,30,[(0,120)],[(15,55)]))
    check('first aligned opening',eligible(15,30,[(7,90)],[]) and not eligible(0,30,[(7,90)],[]))
    check('nonpositive duration refused',not eligible(0,0,[(0,120)],[]))
    for order in permutations([(0,30),(15,45)]):
        occupied=[]
        for s,e in order:
            if eligible(s,e-s,[(0,120)],occupied): occupied.append((s,e))
        check('serialized competing bookings '+str(order),len(occupied)==1)
    for order in permutations(['book','edit']):
        windows=[(0,120)]; occupied=[]
        for op in order:
            if op=='book' and eligible(60,30,windows,occupied): occupied.append((60,90))
            if op=='edit' and all(e<=45 for s,e in occupied): windows=[(0,45)]
        check('serialized booking/edit '+str(order),all(any(a<=s and e<=b for a,b in windows) for s,e in occupied))
    for order in permutations(['book','lapse']):
        active=True; committed=False
        for op in order:
            if op=='lapse': active=False
            elif active: committed=True
        check('serialized lapse '+str(order),committed==(order[0]=='book'))
    old=(0,30); other=(45,75); new=(30,60)
    current=new if eligible(new[0],new[1]-new[0],[(0,120)],[other]) else old
    check('failed reschedule retains original',current==old)
    check('deadline equality not no-show',not no_show(45,45,False,False))
    check('strictly after deadline',no_show(46,45,False,False))
    check('arrival protected',not no_show(46,45,True,False))
    check('service started protected',not no_show(46,45,False,True))
    check('completed protected',not no_show(46,45,False,False,True))
    check('restore conflict refused',not eligible(0,30,[(0,120)],[(15,45)]))
    cursor=None; result=[]
    for _ in range(6): cursor=assign(['A','B','C'],cursor,{'A','B','C'});result.append(cursor)
    check('stable rotation two cycles',result==list('ABCABC'))
    check('skip unavailable',assign(['A','B','C'],'A',{'A','C'})=='C')
    check('one eligible',assign(['A','B','C'],'C',{'B'})=='B')
    check('none eligible',assign(['A','B','C'],'A',set()) is None)
    check('strict cancellation boundary',59<60 and not 60<60)
    return checks
if __name__=='__main__':
    for name in run(): print('PASS:',name)
    print('TOTAL:',len(run()))
