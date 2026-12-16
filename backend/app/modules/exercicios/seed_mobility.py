"""Seeds de exercícios de Aquecimento (4) e Alongamento (4)."""

from typing import Any

WARMUP_EXERCISES: list[dict[str, Any]] = [
    {
        "id": "rotacao_ombros",
        "block_key": "warmup",
        "block_name": "Aquecimento",
        "sort_order": 1,
        "name": "Rotação de Ombros",
        "type": "time",
        "duration": 60,
        "target_label": "60 segundos (30s trás / 30s frente)",
        "execution": "Em pé, coluna ereta e braços soltos ao lado do corpo, faça círculos amplos "
        "e lentos com os ombros. 30 segundos girando para trás abrindo o peito e 30 "
        "segundos para frente.",
        "breathing": "Respiração fluida e relaxada, sem prender o ar.",
        "errors": "Evite encolher o pescoço em direção às orelhas ou tensionar os trapézios.",
        "prep_speech": "Vamos começar o aquecimento com Rotação de Ombros. Fique em pé com a "
        "coluna ereta e faça círculos amplos girando primeiro para trás. Atenção "
        "para não encolher o pescoço em direção às orelhas.",
        "mid_cue": "Mantenha o pescoço relaxado e respire fundo.",
        "splits": [
            {
                "atRemaining": 30,
                "text": "Metade do tempo! Agora inverta e gire os ombros para a frente.",
            }
        ],
    },
    {
        "id": "rotacao_quadril",
        "block_key": "warmup",
        "block_name": "Aquecimento",
        "sort_order": 2,
        "name": "Rotação de Quadril e Tornozelos",
        "type": "time",
        "duration": 60,
        "target_label": "60 segundos (quadril e tornozelos)",
        "execution": "Mãos na cintura, faça círculos amplos com o quadril (15s para cada lado). "
        "Depois apoie a mão na parede se precisar e gire cada tornozelo por 15 "
        "segundos.",
        "breathing": "Respiração contínua e controlada.",
        "errors": "Evite movimentos bruscos; se sentir desconforto, reduza a amplitude do círculo.",
        "prep_speech": "Próximo movimento: Rotação de Quadril e Tornozelos. Mãos na cintura, "
        "faça círculos suaves com o quadril. Evite movimentos bruscos.",
        "splits": [
            {"atRemaining": 45, "text": "Inverta o giro do quadril para o outro lado."},
            {"atRemaining": 30, "text": "Agora tire o pé direito do chão e gire o tornozelo."},
            {"atRemaining": 15, "text": "Troque o pé e gire o tornozelo esquerdo."},
        ],
    },
    {
        "id": "marcha_leve",
        "block_key": "warmup",
        "block_name": "Aquecimento",
        "sort_order": 3,
        "name": "Marcha Parada Leve",
        "type": "time",
        "duration": 120,
        "target_label": "2 minutos (sem impacto)",
        "execution": "Caminhe no lugar elevando os joelhos confortavelmente e movimentando os "
        "braços. Comece bem leve no primeiro minuto e acelere um pouco no segundo.",
        "breathing": "Respiração ritmada pelo nariz e boca.",
        "errors": "Não dê saltos e não bata o calcanhar com força no chão. Aterrisse macio com a "
        "ponta do pé primeiro.",
        "prep_speech": "Agora, Marcha Parada Leve por 2 minutos. Caminhe no lugar sem pular, "
        "aterrissando macio para proteger joelhos e tornozelos.",
        "splits": [
            {
                "atRemaining": 60,
                "text": "Metade do tempo! Pode acelerar levemente o ritmo da marcha, "
                "mantendo o passo macio.",
            }
        ],
    },
    {
        "id": "agachamento_curto",
        "block_key": "warmup",
        "block_name": "Aquecimento",
        "sort_order": 4,
        "name": "Agachamento Curto",
        "type": "reps",
        "reps": 10,
        "target_label": "10 repetições (meio agachamento)",
        "execution": "Pés na largura dos ombros, pontas levemente para fora, braços à frente. "
        "Empurre o quadril para trás descendo apenas até a metade e suba contraindo "
        "glúteos.",
        "breathing": "Inspire descendo, solte o ar subindo.",
        "errors": "Não tire os calcanhares do chão e não deixe os joelhos fecharem para dentro.",
        "prep_speech": "Fechando o aquecimento: 10 repetições de Agachamento Curto. Desça apenas "
        "até a metade. Atenção para não tirar os calcanhares do chão e não deixar "
        "os joelhos fecharem para dentro.",
    },
]

COOLDOWN_EXERCISES: list[dict[str, Any]] = [
    {
        "id": "along_peitoral",
        "block_key": "cooldown",
        "block_name": "Alongamento",
        "sort_order": 1,
        "name": "Alongamento de Peitoral na Parede",
        "type": "time",
        "duration": 60,
        "target_label": "60 segundos (30s cada lado)",
        "execution": "Em pé ao lado de uma parede, apoie antebraço e palma na altura do ombro "
        "(cotovelo a 90 graus) e gire suavemente o tronco para o lado oposto. 30 "
        "segundos cada lado.",
        "breathing": "Inspire fundo pelo nariz e solte devagar pela boca.",
        "errors": "Não force a rotação até sentir dor aguda ou formigamento no braço.",
        "prep_speech": "Hora de desacelerar. Alongamento de Peitoral na Parede. Apoie o "
        "antebraço direito e gire suavemente o tronco. Não force até sentir dor "
        "ou formigamento.",
        "splits": [
            {
                "atRemaining": 30,
                "text": "Metade do tempo! Troque de lado agora e alongue o outro peitoral.",
            }
        ],
    },
    {
        "id": "posicao_crianca",
        "block_key": "cooldown",
        "block_name": "Alongamento",
        "sort_order": 2,
        "name": "Posição da Criança",
        "type": "time",
        "duration": 90,
        "target_label": "1 min 30 seg",
        "execution": "Ajoelhado no colchonete, leve o quadril para trás em direção aos "
        "calcanhares, incline o tronco à frente e estenda os braços no chão "
        "relaxando a cabeça.",
        "breathing": "Respiração lenta e profunda, expandindo as costelas nas costas.",
        "errors": "Se os joelhos incomodarem, mantenha o quadril um pouco mais elevado ou "
        "coloque uma toalha dobrada entre coxas e panturrilhas.",
        "prep_speech": "Posição da Criança no colchonete. Leve o quadril para trás e estenda os "
        "braços à frente, respirando bem fundo para soltar a lombar.",
        "mid_cue": "Solte o ar devagar e relaxe os ombros.",
    },
    {
        "id": "posterior_coxa",
        "block_key": "cooldown",
        "block_name": "Alongamento",
        "sort_order": 3,
        "name": "Posterior de Coxa Sentado",
        "type": "time",
        "duration": 90,
        "target_label": "1 min 30 seg (45s cada perna)",
        "execution": "Sentado no colchonete, uma perna estendida à frente e a outra dobrada com "
        "o pé na parte interna da coxa. Incline o tronco a partir do quadril "
        "alcançando a canela ou tornozelo. 45 segundos cada lado.",
        "breathing": "Solte o ar ao inclinar à frente e mantenha respiração calma.",
        "errors": "Não curve demais as costas nem dê impulsos; vá apenas até um alongamento "
        "confortável.",
        "prep_speech": "Posterior de Coxa Sentado. Estenda a perna esquerda à frente e incline o "
        "tronco suavemente sem dar impulsos.",
        "splits": [
            {
                "atRemaining": 45,
                "text": "Troque de perna agora! Estenda a outra perna e relaxe na respiração.",
            }
        ],
    },
    {
        "id": "joelho_peito",
        "block_key": "cooldown",
        "block_name": "Alongamento",
        "sort_order": 4,
        "name": "Joelho ao Peito Deitado",
        "type": "time",
        "duration": 60,
        "target_label": "60 segundos (30s cada lado)",
        "execution": "Deitado de costas, puxe suavemente um joelho dobrado em direção ao peito "
        "com as duas mãos, mantendo a outra perna estendida e relaxada no chão. 30 "
        "segundos cada lado.",
        "breathing": "Respiração profunda e pausada, relaxando ombros e cabeça no colchonete.",
        "errors": "Não levante a cabeça nem tensione os ombros enquanto puxa a perna.",
        "prep_speech": "Último alongamento: Joelho ao Peito Deitado. Puxe o joelho direito "
        "suavemente mantendo cabeça e ombros relaxados no colchonete.",
        "splits": [
            {"atRemaining": 30, "text": "Troque de lado agora! Puxe o joelho esquerdo suavemente."}
        ],
    },
]
