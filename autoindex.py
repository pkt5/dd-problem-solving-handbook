import re,glob
TERMS={
'adder-subtractor':r'adder.{0,3}subtractor','arithmetic shift':r'arithmetic shift','ASM block':r'ASM block','asynchronous reset':r'asynchronous reset',
'BCD':r'\bBCD\b','BCD counter':r'BCD (ripple )?counter','binary counter':r'binary (up |down )?counter','Booth\'s algorithm':r'\bBooth','borrow':r'\bborrow',
'carry lookahead':r'lookahead|\bCLA\b','case statement':r'\\verb\|case|casez','characteristic table':r'characteristic (table|equation)','clock skew':r'\bskew',
'comparator':r'comparator','conditional box':r'conditional box','consensus':r'consensus','control signals':r'control signal','cost':r'\bcost\b',
'critical path':r'critical path','cyclic chart':r'cyclic','D flip-flop':r'\bD flip-flop|\bD:|\bD FF','debouncer':r'debounc','decision box':r'decision box',
'decoder':r'decoder','DeMorgan':r'DeMorgan','demultiplexer':r'demultiplexer','don\'t-care':r'don.t-care','duty cycle':r'duty','dynamic power':r'dynamic power|CV\^2f|V_\{DD\}\^2',
'edge-triggered':r'edge-triggered|edge triggered','encoder':r'encoder','end-around carry':r'end-around','equivalent states':r'equivalent','essential prime implicant':r'essential',
'excess-3':r'[Ee]xcess-3','excitation table':r'excitation','fan-in':r'fan-in','fan-out':r'fan-out','flip-flop conversion':r'conversion|convert one flip-flop|build a .target',
'frequency divider':r'divid','full adder':r'full adder|\bFA\b','full subtractor':r'full subtractor','GCD':r'\bGCD','glitch':r'glitch','Gray code':r'Gray',
'half adder':r'half adder','hold time':r'\bhold\b','JK flip-flop':r'\bJK\b','Johnson counter':r'Johnson','K-map':r'K-map','latch':r'\blatch',
'LFSR':r'LFSR','lock-out':r'lock-?out|lock-up','maxterm':r'maxterm','Mealy machine':r'Mealy','metastability':r'metastab','minterm':r'minterm',
'mod-N counter':r'mod-\$?N|mod-\$N\$','Moore machine':r'Moore','most negative number':r'most negative|-2\^\{n-1\}','multiplexer':r'multiplexer|\bmux',
'NAND':r'\bNAND','noise margin':r'noise margin|NM_','non-blocking assignment':r'non-blocking|<=','NOR':r'\bNOR\b','one-hot':r'one-hot',
'open collector':r'open.collector|\bOC\b','overflow':r'overflow','PAL':r'\bPAL\b','parallel load':r'parallel load','parity':r'parity','partition refinement':r'partition',
'PLA':r'\bPLA\b','POS':r'\bPOS\b','power dissipation':r'power','prime implicant':r'prime implicant|\bPIs?\b','priority encoder':r'priority encoder','propagation delay':r't_\{pd\}|propagation delay',
'pull-up resistor':r'pull-up','race':r'\brace','register transfer':r'register transfer|\\gets','ring counter':r'[Rr]ing counter','ripple carry adder':r'ripple.carry|RCA',
'ripple counter':r'ripple (up-)?counter|[Rr]ipple \(','ROM':r'\bROM\b','Schottky':r'Schottky','self-complementing':r'self-complementing','self-correcting':r'self-correct|self-starting',
'sensitivity list':r'sensitivity','sequence detector':r'detector','sequence generator':r'sequence generator','serial adder':r'serial adder','setup time':r'setup|t_\{su\}',
'shift register':r'shift register','sign extension':r'sign extension|sign-extend','signed magnitude':r'[Ss]igned magnitude','SOP':r'\bSOP\b','SR latch':r'SR latch|\bSR\b',
'state assignment':r'state assignment|[Aa]ssign codes','state box':r'state box','state diagram':r'state diagram','state reduction':r'reduc','state table':r'state table',
'synchronous counter':r'[Ss]ynchronous counter|[Ss]ynchronous,','T flip-flop':r'\bT flip-flop|\bT:|T=1','testbench':r'testbench','three-state':r'[Tt]ri-state|three-state',
'totem-pole':r'[Tt]otem','transmission gate':r'[Tt]ransmission gate|\bTG\b','truth table':r'truth table','two\'s complement':r'2.s complement','unused states':r'unused',
'universal shift register':r'[Uu]niversal shift','up/down counter':r'[Uu]p/?.?[Dd]own','Verilog!always block':r'always @','Verilog!parameter':r'parameter','Verilog!generate':r'genvar|generate',
'wired-AND':r'wired.AND','XOR':r'\bXOR|\\oplus','\\$display':r'\$display','\\$monitor':r'\$monitor','\\$strobe':r'\$strobe','5-variable K-map':r'[Ff]ive-variable',
'Petrick\'s method':r'Petrick','implementation table':r'implementation table','array multiplier':r'array multiplier','shift--add multiplier':r'shift--add',
'speed--power product':r'speed--power|PDP','BJT':r'\bBJT','CMOS':r'CMOS','TTL':r'\bTTL','DTL':r'\bDTL','RTL (resistor-transistor logic)':r'\bRTL\b gate|RTL and DTL|In RTL',
'datapath':r'datapath','status signal':r'status signal','controller design':r'control unit|controller','overdrive factor':r'overdrive','arbiter':r'arbiter',
}
for p in sorted(glob.glob('chapters/*.tex')):
    if '00_front' in p or '16_formulas' in p: continue
    s=open(p,encoding='utf8').read()
    s=re.sub(r'\\index\{[^{}]*\}%AUTO\n?','',s)
    parts=re.split(r'(?m)^(\\(?:chapter|section|subsection)\*?\{.*\}.*)$',s)
    out=[parts[0]]; n=0
    for i in range(1,len(parts),2):
        head=parts[i]; body=parts[i+1]
        clean=re.sub(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}','',body,flags=re.S)
        add=[t for t,rx in TERMS.items() if re.search(rx,clean)]
        n+=len(add)
        out.append(head+'\n'+''.join('\\index{%s}%%AUTO\n'%t for t in add)+body.lstrip('\n'))
    open(p,'w',encoding='utf8').write(''.join(out))
    print(p,n)
