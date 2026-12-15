# Secção 8 (SVM): apoio ao estudo

Ficheiro de apoio, fora do notebook entregue. Tem o glossário da secção 8, as perguntas-guia de cada alínea e o texto das conclusões que está no notebook, para reescrever por palavras próprias e para preparar a defesa.

## Glossário

Explicação curta de cada termo usado nesta secção, pela ordem em que aparece.

**Ideia geral do SVM (T8)**

| Termo | O que significa |
|---|---|
| **Hiperplano** | A "fronteira" que separa as classes: uma reta em 2 dimensões, um plano em 3 e um hiperplano em mais dimensões (aqui são 26, uma por coluna). Equação: β . x + β0 = 0. De um lado ficam os pacientes de uma classe e do outro os da outra. |
| **Vetor normal (β)** | O vetor perpendicular ao hiperplano. Diz para onde a fronteira está "virada"; o sinal de β . x + β0 diz de que lado está cada paciente. |
| **Margem** | A distância entre o hiperplano e os pacientes de treino mais próximos. O SVM escolhe a fronteira com a **maior margem**, porque uma fronteira com folga erra menos em pacientes novos. Maximizar a margem é o mesmo que minimizar ½ \|\|β\|\|². |
| **Vetores de suporte (SV)** | Os pacientes que ficam em cima da margem, dentro dela ou do lado errado. São os **únicos** que definem a fronteira: se tirássemos os outros, o modelo ficava igual. Muitos SV querem dizer classes muito misturadas. |
| **Classificador de margem máxima** | SVM sem erros nenhuns: só existe se as classes forem separáveis por um hiperplano, o que não acontece nos nossos dados. |
| **Soft margin (Support Vector Classifier)** | Versão que aceita alguns pacientes dentro da margem ou do lado errado, a troco de uma margem mais larga e mais estável. |
| **Hinge loss** | A "perda" do SVM: um paciente bem classificado e fora da margem custa 0; dentro da margem ou do lado errado custa proporcionalmente à distância. Por isso só os SV contam. |
| **`C`** | O custo de cada erro de treino (no sklearn). `C` pequeno: tolera erros, margem larga, mais SV, modelo mais simples (mais viés, menos variância). `C` grande: margem estreita, ajusta-se mais ao treino (risco de sobreajuste). Faz o papel de 1/λ da Ridge e do Lasso. |

**Kernels**

| Termo | O que significa |
|---|---|
| **Kernel** | Uma função K(x, x') que mede a semelhança entre dois pacientes. Trocar o kernel muda a forma da fronteira (reta, curva, regiões fechadas). |
| **Kernel trick** | Truque que permite calcular a fronteira como se os dados estivessem num espaço com muitas mais dimensões (onde ficam separáveis), **sem construir esse espaço**: só é preciso calcular K entre pares de pacientes. |
| **`linear`** | K = x . x'. Fronteira plana; é o Support Vector Classifier. |
| **`poly`** | K = (gamma x . x' + coef0)^degree. Fronteira curva, como uma regressão com os produtos das variáveis até ao grau `degree`. |
| **`rbf`** | K = exp(-gamma \|\|x - x'\|\|²). A semelhança depende da distância: pacientes próximos influenciam-se muito, afastados quase nada. Dá regiões fechadas; é o mais flexível. |
| **`sigmoid`** | K = tanh(gamma x . x' + coef0). Parecido com uma rede neuronal de uma camada; não é um kernel "válido" para todos os parâmetros e costuma ser instável. |
| **`gamma`** | O "alcance" de cada paciente nos kernels `rbf`, `poly` e `sigmoid`. `gamma` pequeno: cada ponto influencia uma zona larga, fronteira suave (risco de *underfit*). `gamma` grande: cada ponto só influencia a vizinhança, fronteira cheia de curvas (risco de *overfit*, quase todos viram SV). |
| **`gamma = 'scale'`** | Valor por omissão: 1 / (nº de colunas x variância). Depois de escalar, dá 1/26, cerca de 0.038. |
| **`degree`** | O grau do polinómio no kernel `poly` (2 = curvas simples, 4 ou 5 = muito flexível). |
| **`coef0`** | Termo constante dos kernels `poly` e `sigmoid`. Com `coef0 = 1` o `poly` inclui também os termos de grau mais baixo (não só os de grau `degree`). |

**Três classes**

| Termo | O que significa |
|---|---|
| **One-vs-One (OvO)** | Um SVM por cada par de classes: com 3 classes são 3 (DI vs HT, DI vs N, HT vs N). Cada um vota e ganha a classe com mais votos. É o que o `SVC` faz sempre. |
| **One-vs-Rest (OvR)** | Um modelo por classe, essa classe contra todas as outras (é o que o GAM da secção 6 faz). |
| **Multinomial (softmax)** | Um único modelo que dá as 3 probabilidades ao mesmo tempo (Regressão Logística da secção 4). |
| **`decision_function`** | O "valor bruto" do SVM antes de decidir a classe: a distância (com sinal) à fronteira. Com `decision_function_shape='ovo'` dá um valor por par; com `'ovr'` só muda o formato para um valor por classe, **o treino é o mesmo**. |
| **`n_support_`, `dual_coef_`, `intercept_`** | Atributos do modelo treinado: nº de SV por classe, os pesos de cada SV e o termo independente β0 de cada par. |

**Afinação e avaliação (protocolo comum)**

| Termo | O que significa |
|---|---|
| **`StandardScaler` + `Pipeline`** | Põe todas as colunas com média 0 e variância 1. É obrigatório no SVM porque ele usa distâncias e produtos internos: sem isto, as variáveis com números grandes mandavam em tudo. Dentro do pipeline, o scaler só aprende com o treino de cada fold (não "espreita" os dados de validação). |
| **`class_weight`** | Peso de cada classe nos erros. `None`: todos iguais (o modelo ignora a HT, que é rara). `'balanced'`: peso inversamente proporcional ao tamanho da classe. `CW`: os pesos escolhidos na secção 5.1. |
| **`GridSearchCV`** | Experimenta todas as combinações de uma grelha de hiperparâmetros e avalia cada uma com validação cruzada. |
| **Escala logarítmica (`logspace`)** | Valores igualmente espaçados em "ordens de grandeza" (0.01, 0.1, 1, 10...), porque o efeito de `C` e `gamma` é multiplicativo. |
| **Validação cruzada (`fs_cv`, k = 10)** | O treino é dividido em 10 partes; treina-se em 9 e avalia-se na que sobra, 10 vezes. Dá 10 notas: a média diz quão bom é o modelo e o desvio-padrão quão estável. Os folds são sempre os mesmos para todos os modelos. |
| **Desvio-padrão (Std) vs erro-padrão (SE)** | Std: quanto o F1 varia de fold para fold. SE = Std / √10: a incerteza da **média** do F1. A regra 1-SE usa o SE. |
| **Regra 1-SE** | Entre todas as configurações cujo F1 em CV fica a menos de 1 SE da melhor (diferença que pode ser só sorte dos folds), escolhe-se a **mais simples**. Aqui, "mais simples" quer dizer a que tem a **menor diferença treino - CV** (a que menos sobreajusta), o mesmo critério para todos os kernels. |
| **Limite da grelha** | Se o valor escolhido (ou o melhor) fica na ponta da grelha, o ótimo pode estar fora dela, e a grelha deve ser alargada. |
| **Sobreajuste (*overfit*)** | O modelo decora o treino (F1 de treino muito acima do de CV) e generaliza mal. **Subajuste (*underfit*)**: o modelo é simples demais e falha até no treino. |
| **Teste (holdout)** | Os 400 pacientes separados no início, nunca usados para escolher nada. Só servem para confirmar, no fim, se o modelo generaliza. |
| **Accuracy, Precision, Recall, Specificity, F1** | Ver a tabela das cinco métricas mais abaixo. **F1 macro**: média do F1 das 3 classes, com o mesmo peso para cada uma (incluindo a HT). |
| **`CalibratedClassifierCV`** | O SVM não dá probabilidades diretamente; esta função converte a `decision_function` em probabilidades (addendum de T8). Só seria preciso para curvas ROC ou para mudar o limiar de decisão. |

## Regra 1-SE: como explicar na defesa

- **O que vem das aulas:** a regra 1-SE (T5, ISLP cap. 6) e a ideia de que `C` e `gamma` controlam o sobreajuste (T8 p.22 e addendum).
- **O problema da ordem dos slides (regra A):** ordenar por menor `C` e depois por menor `gamma` olha para um hiperparâmetro de cada vez. Como `C` e `gamma` se compensam, a configuração escolhida pode decorar mais o treino do que a melhor (no `poly`: `C` = 0.01, mas `gamma` = 0.3 e grau 3).
- **A nossa regra (B):** dentro de 1 SE, a menor diferença treino - CV. Mede diretamente o sobreajuste, é igual para todos os kernels e é a medida "Treino - CV" da secção 7. Uma diferença negativa (CV acima do treino) conta como 0, porque é ruído dos folds ou *underfitting*; em empate fica a de maior F1 em CV.
- **Os outros métodos:** a regra 1-SE é a mesma; muda a medida de "mais simples" (folhas na árvore, `min_samples_leaf` na RF, `C` no Lasso). No SVM não há um hiperparâmetro único que meça a complexidade.
- **Frase:** "Entre os modelos empatados dentro de 1 SE escolhemos o que menos sobreajusta, medido pela diferença entre o F1 de treino e o de CV, porque no SVM `C` e `gamma` se compensam e não há uma ordem única de simplicidade."

## 8.1 Kernels sem otimização

### Perguntas-guia

1. Que kernel tem o melhor F1 macro em CV? A diferença para os outros é maior do que o desvio-padrão entre folds?
2. A fronteira linear chega, ou os kernels não lineares (`rbf`, `poly`) ganham alguma coisa? O que diz isto sobre a separação das classes (ligar à EDA)?
3. O que mostra o número de vetores de suporte? (Uma fração muito grande do treino como vetores de suporte indica classes muito sobrepostas e uma margem mal definida.)
4. Como fica a classe HT sem pesos de classe? Olhar para as quatro métricas de HT: um Recall de 0 com Specificity de 1 quer dizer que o modelo **nunca** prevê HT (não há falsos alarmes porque não há alarmes nenhuns). Porque é que a Accuracy continua alta (entre 0.85 e 0.94) apesar disso?
5. O kernel `sigmoid` comporta-se pior? Porquê?

### Texto no notebook (para reescrever)

1. **Sem afinação não há um kernel claramente melhor.** O `poly` tem o melhor F1 macro em CV (0.627 ± 0.038), seguido do `rbf` (0.619 ± 0.008) e do `linear` (0.606 ± 0.012). As diferenças entre os três são menores do que o desvio-padrão do `poly` entre folds. O `sigmoid` fica claramente atrás (0.528).
2. **Os kernels não lineares ganham pouco e já sobreajustam.** A diferença treino - CV é de 0.16 no `poly` e de 0.14 no `rbf`, contra 0.01 no `linear`: com os valores por omissão, a flexibilidade extra serve sobretudo para se ajustar ao treino.
3. **As classes estão muito sobrepostas.** Entre 27% e 49% do treino são vetores de suporte, e os 66 pacientes HT são todos vetores de suporte em todos os kernels: nenhum fica do lado certo e fora da margem. É coerente com a EDA, em que só a `HbA1c_level` separa bem a DI e nenhuma variável separa bem a HT.
4. **Sem pesos de classe, o SVM nunca prevê HT.** O Recall de HT é 0 em todos os kernels, com Specificity de HT igual (ou quase) a 1: não há falsos alarmes porque não há alarmes. Mesmo assim a Accuracy fica entre 0.85 e 0.94, porque a HT é só 4% dos pacientes. É por isso que o protocolo usa o F1 macro e não a Accuracy.
5. **O `sigmoid` é o pior em todas as métricas** (F1 em CV 0.528, Accuracy 0.85): não é um kernel válido para todos os valores de `gamma` e `coef0`, e com os valores por omissão a fronteira fica mal definida.

## 8.2 Três classes

### Perguntas-guia

1. Explicar a votação OvO com o nosso caso (3 classificadores).
2. Comparar com as estratégias usadas no resto do projeto: **multinomial/softmax** na Regressão Logística (secção 4) e **One-vs-Rest** no GAM (secção 6).
3. Vantagem do OvO aqui: cada subproblema só tem duas classes e é mais pequeno. Para HT isso importa? (O par HT vs DI tem 66 + 374 pacientes, muito menos desequilibrado do que HT contra todos os outros, 66 vs 1534.)

### Texto no notebook (para reescrever)

1. **O `SVC` treina em One-vs-One.** Os valores de decisão dos 3 pares do `SVC` são iguais aos dos 3 classificadores do `OneVsOneClassifier` (diferença nula), e as previsões coincidem em 100% dos pacientes de teste; com o `OneVsRestClassifier` os valores de decisão são diferentes. Cada paciente novo passa pelos 3 classificadores (DI vs HT, DI vs N e HT vs N) e fica com a classe que ganha mais pares. O `decision_function_shape` só muda o formato da saída: as previsões são iguais com `'ovo'` e com `'ovr'`.
2. **Cada método do projeto trata as 3 classes de forma diferente.** A Regressão Logística (secção 4) usa um único modelo **multinomial** (softmax), que dá as 3 probabilidades ao mesmo tempo; o GAM (secção 6) usa **One-vs-Rest**, um modelo por classe contra as outras duas; o SVM usa **One-vs-One**.
3. **O OvO torna o problema da HT menos desequilibrado, mas não resolve o desequilíbrio.** No par DI vs HT há 440 pacientes, 15% deles HT, contra 4% (66 em 1600) no problema "HT vs resto" do OvR. Mesmo assim, sem pesos de classe a HT nunca é prevista (secção 8.1): o OvO ajuda, mas não substitui os pesos de classe.

## 8.3 Afinação e generalização

### Perguntas-guia

1. A afinação melhora o F1 em CV em relação à alínea 8.1? Mais do que o desvio-padrão entre folds?
2. A diferença **treino - CV** diminuiu ou aumentou? (Uma diferença grande indica sobreajuste.)
3. O F1 de teste fica dentro de média ± desvio-padrão da CV? (Se sim, a estimativa de CV é fiável.)
4. Fração de vetores de suporte: com `gamma` grande quase todos os pontos são vetores de suporte, um sinal de sobreajuste local.
5. Que `class_weight` foi escolhido e qual o efeito no recall de HT?
6. Com as cinco métricas: os pesos de classe aumentam o **Recall** de HT, mas o que acontece à **Precision** e à **Specificity** de HT? (Mais doentes apanhados custa mais falsos alarmes.) Porque é que a Accuracy desce quando o F1 macro sobe?

### Texto no notebook (para reescrever)

1. **A afinação melhora todos os kernels.** O F1 em CV passa de 0.606 para 0.664 no `linear`, de 0.627 para 0.703 no `poly`, de 0.619 para 0.691 no `rbf` e de 0.528 para 0.658 no `sigmoid`. No `poly` e no `rbf` o ganho (0.07 a 0.08) é maior do que o desvio-padrão entre folds (cerca de 0.045), por isso não é sorte dos folds.
2. **A regra 1-SE com a ordem dos slides não reduz o sobreajuste.** No `poly` e no `rbf`, ordenar por menor `C` e depois por menor `gamma` (regra A) escolhe a própria configuração com o melhor F1 em CV, que é também a que mais se ajusta ao treino (diferença treino - CV de 0.15 e 0.14). No `poly` isso acontece porque o `C` pequeno (0.01) é compensado por `gamma` = 0.3 e grau 3. A regra B (menor diferença treino - CV) reduz essa diferença para 0.11 no `poly` e para 0.08 no `rbf`, com um F1 em CV dentro de 1 SE. No `linear` as duas regras coincidem e no `sigmoid` a diferença é pequena (0.037 contra 0.028).
3. **Os modelos afinados generalizam.** O F1 de teste fica dentro de média ± desvio-padrão da CV nos 4 kernels afinados (sem afinação só o `poly` cumpria). Os vetores de suporte descem de 44% para 36% do treino no `rbf`.
4. **O gráfico de vetores de suporte vs `gamma` tem a forma dos slides.** Com `C` = 316, o número de vetores de suporte é mínimo em `gamma` = 0.01 (30% do treino) e o F1 em CV é máximo entre 0.001 e 0.01 (0.69). A partir de `gamma` = 0.3 o F1 em CV cai para 0.46 e menos, enquanto o F1 de treino chega a 1: é o *overfit* do addendum de T8, com quase todos os pacientes como vetores de suporte.
5. **Os pesos de classe `CW` foram escolhidos nos 4 kernels.** O Recall de HT no teste passa de 0 para 0.35 no `poly` e no `rbf` (6 dos 17 doentes HT) e para 0.41 no `sigmoid`.
6. **Detetar mais HT custa falsos alarmes.** No `rbf` afinado a Precision de HT é 0.16 (a maioria dos alarmes de HT são falsos) e a Specificity de HT desce de 1.00 para 0.92. A Accuracy desce de 0.94 para 0.87 enquanto o F1 macro sobe: o modelo passa a arriscar HT, erra mais pacientes N e DI, mas trata melhor a classe rara, que é o que o F1 macro mede.
7. **Limites das grelhas.** Os avisos da configuração com o melhor F1 (`poly` e `sigmoid`) estão na diagonal `C` x `gamma` explicada acima, em que os dois parâmetros se compensam e o F1 em CV quase não muda. Das configurações escolhidas, só o `sigmoid` fica no limite (`C` = 1000), na mesma diagonal, e fica fora de 1 SE do melhor kernel (8.4), por isso não muda a escolha final. O `degree` = 2 do `poly` escolhido é o grau mais baixo da grelha, mas abaixo dele a fronteira seria linear (o kernel `linear`).

## 8.4 Melhor SVM

### Perguntas-guia

1. Porque é que este kernel e esta configuração foram escolhidos (F1 em CV, regra 1-SE, interpretabilidade).
2. O SVM é melhor do que a LR/LDA (secções 4 e 5), a árvore e a Random Forest (secção 7)? A diferença é maior do que o desvio-padrão entre folds?
3. Que custo tem em interpretabilidade face à árvore de decisão e ao GAM? (Num contexto clínico, um médico precisa de perceber a decisão.)
4. O GAM é binário (One-vs-Rest), por isso compara-se à parte, com as métricas da classe correspondente.
5. Opcional: probabilidades com `CalibratedClassifierCV` (addendum dos slides), se forem precisas para curvas ROC ou para ajustar o limiar de HT.

### Texto no notebook (para reescrever)

1. **O melhor SVM é o `rbf`** com `C` = 316, `gamma` = 0.001 e `class_weight` = `CW`. O `poly` tem o melhor F1 em CV (0.703) e o `rbf` (0.691) está dentro de 1 SE; pelo mesmo critério da 8.3, fica o que menos sobreajusta (diferença treino - CV de 0.08 no `rbf`, contra 0.11 no `poly`). No teste, o `rbf` tem F1 macro de 0.682, Recall de HT de 0.35 e Accuracy de 0.87.
2. **A comparação entre kernels em CV favorece as grelhas maiores.** Cada F1 em CV afinado é o melhor de um número diferente de configurações, todas nos mesmos 10 folds: 33 no `linear`, 363 no `rbf`, 432 no `poly` e 462 no `sigmoid`. Quanto mais configurações, maior o otimismo descrito na 8.3, por isso a vantagem em CV do `poly` e do `rbf` sobre o `linear` (que fica fora de 1 SE, 0.664 contra o limiar de 0.688) é em parte um efeito do tamanho da grelha. No teste, que não entrou em nenhuma escolha, o `poly` (0.689) e o `rbf` (0.682) continuam acima do `linear` (0.642): a ordem dos kernels confirma-se, mas o limite de 1 SE entre eles não deve ser lido como exato.
3. **O SVM fica atrás das árvores e da Random Forest.** Em CV, a Random Forest afinada (0.720) e as duas árvores podadas (0.713) ficam acima do SVM (0.691). A diferença para a RF (0.029) é menor do que o desvio-padrão entre folds (cerca de 0.045), por isso em CV estão próximos; mas no teste (0.744 e 0.748, contra 0.682) e no Recall de HT (0.65 e 0.53, contra 0.35) a RF e a árvore são claramente melhores.
4. **Face aos modelos lineares da Parte 1, o ganho do SVM não se confirma no teste.** Em CV o SVM fica acima da Regressão Logística com Lasso 1-SE (0.645) e da LDA (0.612), mas no teste a Regressão Logística tem F1 macro de 0.706, acima do SVM. A diferença em CV é da ordem do desvio-padrão da Regressão Logística entre folds (0.059), e parte dela vem de o SVM ter sido escolhido entre centenas de configurações nos mesmos folds (ponto 2). A não linearidade do kernel ajuda pouco nestes dados, o que é coerente com a EDA: a separação das classes depende sobretudo da `HbA1c_level`, a que uma fronteira linear já se adapta.
5. **O SVM é o menos interpretável.** Com kernel `rbf` não há coeficientes que se possam ler (só o kernel `linear` tem `coef_`), ao contrário da árvore (regras do tipo "se `HbA1c_level` > 6.67 então DI") e do GAM (uma curva de efeito por variável). Num contexto clínico, com um desempenho igual ou pior, não há razão para preferir o SVM.
6. **O SVM não fica entre os dois melhores modelos** usados nas secções 9 e 10: entre os modelos avaliados até aqui, a Random Forest afinada e a árvore podada têm melhor F1 em CV e no teste.
7. **Não feito (opcional no enunciado):** probabilidades com `CalibratedClassifierCV` (addendum de T8). Só seriam precisas para curvas ROC ou para mudar o limiar de decisão da HT.
