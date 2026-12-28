# (codice) -> lista (progetto, stato, fonte)   stato: usato | prova | dubbio
from collections import defaultdict
P=defaultdict(list)
def a(codici,prog,stato,fonte):
    for c in codici.split(','): P[c.strip()].append((prog,stato,fonte))
PINI='Pini'; R23='Al Risanamento 23'; R24='Al Risanamento 24'; R25='Al Risanamento 25'
# --- Pini
a('3595 U,7487 U,2123 U,330 U,2965 U',PINI,'usato','impaginati di stampa, tabella Monday')
a('286 U',PINI,'usato','impaginati di stampa (286 U), tabella Monday')
a('2418 U',PINI,'dubbio','nel file è «7480»; la 2252 U ha la stessa ricetta')
a('2372 U,230 U,2388 U,Pantone Reflex Blue U,309 U,323 U,7489 U,358 U,183 U,2130 U,2132 U,3536 U,Black 6 U,336 U,329 U,567 U',PINI,'prova','colonna «Progetto» di Monday; non è fra i 7 colori stampati')
# --- Risanamento
a('1235 U',R23,'usato','file di stampa 2023, tabella Monday')
a('1235 U',PINI,'dubbio','etichetta «PINI» su Monday, ma non è fra i 7 colori stampati')
a('1767 U,2356 U',R23,'usato','file di stampa 2023, tabella Monday')
a('1905 U,2142 U,2402 U',R23,'usato','file di stampa 2023')
a('286 U',R23,'dubbio','lo pensi tu; il file del 30/11/2023 dice «Blu [AS22]»')
a('Pink U',R23,'dubbio','«Bordeaux» su Monday; il borgogna stampato può essere un altro')
a('3517 U,7649 U',R23,'dubbio','vecchio nome «Rosso Risanamento A/B»; anno non scritto')
a('1235 U,2402 U,286 U',R24,'usato','file di stampa 2024')
a('250 U,189 U',R24,'dubbio','nel file 705 U e 189 U: probabile')
a('2339 U',R24,'prova','vecchio nome «Pesca (D) Risanamento 24»')
a('2344 U',R24,'prova','vecchio nome «Pesca Risanamento 24 C»')
a('2023 U',R24,'prova','vecchio nome «Arancio Risanamento 24 A»')
a('486 U',R24,'prova','vecchio nome «Arangio \'24 Risanamento B»')
a('1935 U,234 U,225 U',R24,'dubbio','vecchio nome «Bouganville»; anno non scritto')
a('233 U',R24,'dubbio','vecchio nome «Bouganville (F)»; anno non scritto')
a('674 U',R24,'dubbio','vecchio nome «V3 Risanamento»; anno non scritto')
a('1235 U,3595 U,7487 U,286 U,330 U,2965 U',R25,'usato','file di stampa 2025')
a('2418 U',R25,'dubbio','stesso verde medio dei Pini')
a('204 U',R25,'usato','vecchio nome «Rosino Risanamento 25 B (def)», file 2025')
a('233 U,Pink U',R25,'dubbio','il «rosa acceso» del file può essere uno di questi due')
a('1895 U,327 U,3298 U,2266 U,553 U,3515 U',R23,'dubbio','prove per Berton di agosto 2023, progetto non scritto')
P['189 U'].append((R23,'dubbio','prova per Berton del 23/8/23, progetto non scritto'))
# --- Medea
a('1235 U','Dea','usato','diario di stampa 16/11/2026')
a('543 U','Dea','usato','diario di stampa 16/11/2026')
a('286 U','Dea','usato','diario di stampa 16/11/2026')
a('2372 U','Dea','usato','diario di stampa 17/11/2026')
a('121 U','Dea','prova','previsto, poi sostituito dal 1235 U')
a('543 U','Profilo Medea e Profilo Giasone','usato','diario di stampa 14/11/2026')
a('2372 U','Profilo Medea e Profilo Giasone','usato','diario di stampa 15/11/2026')
a('286 U,2145 U,2372 U','Rupe','dubbio','scelti con Rita il 17/11/2026; al 19/11 non ancora stampata')
a('543 U,2372 U','Più in alto','dubbio','scelti con Rita il 17/11/2026; al 19/11 non ancora stampata')
# --- altri
a('7499 U','Packaging Hyena','prova','«Cremino Tark», tabella Monday 2024; stampa non verificata')
a('Pantone Yellow U','Cigarette Break (copertina)','dubbio','vecchio nome «cover Martoz Cigarette»; file di stampa vuoti, non leggibili')
a('354 U','La Part des Hommes','dubbio','vecchio nome «Verde VA Part Des Hommes»; file di stampa vuoti, non leggibili')
PROG={ # autore, anno
 'Pini':('Matteo Berton','2024'),R23:('Matteo Berton','2023'),R24:('Matteo Berton','2024'),R25:('Matteo Berton','2025'),
 'Dea':('Rita Petruccioli','2026'),'Profilo Medea e Profilo Giasone':('Rita Petruccioli','2026'),'Rupe':('Rita Petruccioli','2026'),'Più in alto':('Rita Petruccioli','2026'),
 'Packaging Hyena':('Tark','2024'),'Cigarette Break (copertina)':('Martoz','2019'),'La Part des Hommes':('Matteo Berton','2024')}
