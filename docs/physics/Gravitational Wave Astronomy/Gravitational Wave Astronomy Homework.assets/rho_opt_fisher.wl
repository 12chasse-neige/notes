(* (c) The mass phase term is proportional to Mc^(-5/3). *)
massPhase[f_] := 3/128 (Pi f mc0 4.92549 10^-6)^(-5/3)
dLogMc[f_] := (5/6 - I (5/3) massPhase[f]) hComplex[f]
dLogD[f_] := -hComplex[f]

(* Each entry is the inner product of two waveform derivatives. *)
gMM = innerProduct[dLogMc, dLogMc];
gMD = innerProduct[dLogMc, dLogD];
gDD = innerProduct[dLogD, dLogD];
FisherMatrix = {{gMM, gMD}, {gMD, gDD}};
MatrixForm[FisherMatrix]

(* The standard deviations of log Mc and log D are fractional errors. *)
cov2 = Inverse[FisherMatrix];
massError2 = Sqrt[cov2[[1,1]]];
distanceError2 = Sqrt[cov2[[2,2]]];
{massError2, distanceError2}

(* (d) Add coalescence time and phase in that order. *)
dTime[f_] := I 2 Pi f hComplex[f]
dPhase[f_] := -I hComplex[f]

(* For example, fisherEntry[1,3,20] pairs dLogMc with dTime. *)
derivatives = {dLogMc, dLogD, dTime, dPhase};
fisherEntry[i_, j_, low_] := innerProduct[derivatives[[i]], derivatives[[j]], Sn, {low,1000}]
fisher4[low_] := Table[fisherEntry[i,j,low], {i,1,4}, {j,1,4}]

(* Invert all four rows and columns before reading the first two errors. *)
full20 = fisher4[20];
cov20 = Inverse[full20];
massError20 = Sqrt[cov20[[1,1]]];
distanceError20 = Sqrt[cov20[[2,2]]];
{rhoOpt, massError20, distanceError20}

(* Repeat with the lower cutoff at 40 Hz. *)
full40 = fisher4[40];
cov40 = Inverse[full40];
massError40 = Sqrt[cov40[[1,1]]];
distanceError40 = Sqrt[cov40[[2,2]]];
rho40 = Sqrt[NIntegrate[Integrant[f], {f,40,1000}]];
{rho40, massError40, distanceError40}

(* Ratios of the 40 Hz results to the 20 Hz results. *)
{rho40/rhoOpt, massError40/massError20}
