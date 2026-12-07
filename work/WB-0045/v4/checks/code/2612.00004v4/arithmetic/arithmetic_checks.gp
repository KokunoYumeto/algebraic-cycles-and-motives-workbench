\\ Exact arithmetic audit: PARI/GP 2.19.1; no analytic ranks used.
setrand(1);
Eqs=[[0,-1,1,-10,-20],[0,0,1,-1,0],[0,1,1,-2,0]];
Names=["E11","E37","E389"];
ExpectedDisc=[-11^5,37,389];
ExpectedRank=[0,1,2];
ExpectedTors=[5,1,1];
for(i=1,3,E=ellinit(Eqs[i]);R=ellrank(E);T=elltors(E);C=ell2cover(E);if(E.disc!=ExpectedDisc[i],error("Discriminant mismatch"));if(R[1]!=ExpectedRank[i]||R[2]!=ExpectedRank[i]||R[3]!=0,error("Rank or Cassels correction mismatch"));if(T[1]!=ExpectedTors[i],error("Torsion mismatch"));if(#C!=ExpectedRank[i],error("Two-cover basis size mismatch"));print(Names[i]," discriminant=",E.disc," c4=",E.c4," c6=",E.c6," rank=",R," torsion=",T," covers=",C);print("reduction=",ellglobalred(E));for(j=1,#C,if(subst(C[j][1],x,0)!=1,error("Displayed soluble cover point fails"))));
E=ellinit(Eqs[1]);
print("E11 local 2=",elllocalred(E,2)," local 11=",elllocalred(E,11));
print("E11 2-division polynomial=",elldivpol(E,2));
print("negative control changed coefficient detected=",ellinit([0,-1,1,-10,-19]).disc!=ExpectedDisc[1]);
print("negative control E37 rank zero rejected=",ellrank(ellinit(Eqs[2]))[1]>0);
quit;
