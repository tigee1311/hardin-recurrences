import json, big, verify_all as V, tm
# extra claims read by me from OEIS pages on Dec 16
jobs=[("A302808",{0,1,2,3,5},'hda','column',3,4,6,None),("A302808",{0,1,2,3,5},'hda','column',4,18,20,None),
      ("A302808",{0,1,2,3,5},'hda','column',5,90,92,None),("A302808",{0,1,2,3,5},'hda','row',2,4,None,None),
      ("A302808",{0,1,2,3,5},'hda','row',3,13,15,None),("A302808",{0,1,2,3,5},'hda','row',4,48,50,None),
      ("A302736",{0,1,2,3,4},'hda','column',3,5,None,None),
      ("A303416",{0,1,2,3,4,5},'hda','column',3,3,None,[7,6,8])]
# data checks
d=[1,2,2,4,8,4,8,29,32,8,16,105,169,128,16,32,384,934,1010,512,32,64,1405,5117,8718,6084,2048,64,128,5135]
A=[]
for s in range(2,9):
    for n in range(1,s):
        k=s-n; A.append(big.terms_lumped(k,{0,1,2,3,5},'hda',n)[0][n-1])
print('A302808 data', A[:len(A)]==d[:len(A)], len(A))
print('A302736 first', big.terms_lumped(3,{0,1,2,3,4},'hda',8)[0], [4,32,228,1652,11980,86916,630604,4575332])
print('A303416 first', big.terms_lumped(3,{0,1,2,3,4,5},'hda',8)[0], [4,32,252,1988,15684,123732,976132,7700788])
out=[big.run(*j) for j in jobs]
for r in out: print({x:r[x] for x in r if x not in('q','first')})
json.dump(out,open('results_supp.json','w'))
