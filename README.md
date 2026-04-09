Úloha 3: Proč už nepředpovídáme číslo, ale kategorii?
Protože pro školu je často důležitější konečný verdikt než přesný počet bodů. Pokud student potřebuje 75 bodů ke splnění, je jedno, jestli má 76 nebo 99 – výsledek je "prošel". Klasifikace (0/1) nám umožňuje přesně se zaměřit na to, zda se hranice překročí.

Úloha 4: Jaké jsou hlavní rozdíly mezi skupinami?
(Podívej se na výstup z terminálu. Pravděpodobně zjistíš, že skupina 'passed=1' má mnohem vyšší průměrné hodiny učení a docházku než skupina 0).

Úloha 6: Jak dobře model funguje? Kde dělá chyby?
(Podívej se na Accuracy). "Model má úspěšnost např. 85 %." Chyby zjistíš z "Matice záměn" (Confusion Matrix). Model dělá dva druhy chyb: buď označí studenta, že projde, ale on reálně neprojde (falešně pozitivní), nebo ho označí, že neprojde, ale on to nakonec zvládne (falešně negativní).

Úloha 7: Co znamená pravděpodobnost 0.8? Jak bys rozhodl hranici (threshold)?
Pravděpodobnost 0.8 znamená, že si je model na 80 % jistý, že student zkoušku zvládne. Standardní hranice pro rozhodnutí je 0.5 (nad 50 % = projde). V praxi bychom ale mohli hranici posunout např. na 0.6 nebo 0.7, pokud bychom chtěli mít větší jistotu (být přísnější v odhadech).

Úloha 8: Co zvyšuje šanci na úspěch a co ji snižuje? Dává to smysl?
(Podívej se na výstup koeficientů v logistické regresi). Kladné hodnoty koeficientů šanci zvyšují (pravděpodobně učení a docházka), záporné ji snižují (např. absence). Dává to perfektní smysl, protože to reflektuje logiku reálného světa.

Úloha 9: Kdy bychom měli studenta „varovat“, že pravděpodobně neprojde? Jak bys použil model v praxi?
Model bych použil zhruba v polovině semestru. Spočítal bych si pravděpodobnosti všech studentů. Pravidlo pro varování: Pokud má student pravděpodobnost úspěchu pod nějakou kritickou hranicí (např. < 0.4 tedy méně než 40 %), automaticky bych mu odeslal e-mail s nabídkou doučování nebo konzultace, protože data ukazují, že je v ohrožení.