import sys,json,re,difflib
src=open("/tmp/claude-0/s/848832491506/scratchpad/vocheck12v3.py").read().split("rep = {}")[0]
exec(src)
EXTRA.update({"schweickart":"SH W AY K AA R T","kerwin":"K ER W IH N"})
def align(wav,text):
    T=[];
    for w in text.split():
        for t in toks(w): T.append(t)
    d=Decoder(samprate=16000,beam=1e-100,wbeam=1e-80,pbeam=1e-100,logfn="/dev/null")
    for t in set(T):
        if d.lookup_word(t) is None: d.add_word(t,EXTRA[t],False)
    d.set_align_text(" ".join(T)); d.start_utt(); d.process_raw(raw(wav),full_utt=True); d.end_utt()
    seg=list(d.seg()); ws=[s for s in seg if s.word not in("<s>","</s>","<sil>")]
    return T,ws,seg
def free(wav,T):
    d2=Decoder(samprate=16000,logfn="/dev/null")
    for t in set(T):
        if d2.lookup_word(t) is None: d2.add_word(t,EXTRA[t],False)
    d2.start_utt(); d2.process_raw(raw(wav),full_utt=True); d2.end_utt()
    return d2.hyp().hypstr.split() if d2.hyp() else []
