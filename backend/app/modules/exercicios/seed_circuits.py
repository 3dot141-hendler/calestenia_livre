"""Seeds de exercícios do Circuito A (5) e Circuito B (5)."""

from typing import Any

CIRCUIT_A_EXERCISES: list[dict[str, Any]] = [
    {
        "id": "agachamento_cadeira",
        "block_key": "circuitA",
        "block_name": "Treino A",
        "sort_order": 1,
        "name": "Agachamento Livre com Cadeira",
        "type": "reps",
        "reps": 12,
        "target_label": "10 a 12 repetições",
        "execution": "Cadeira firme atrás de você. Pés na largura dos ombros, braços estendidos "
        "à frente. Desça jogando o quadril para trás, encoste de leve no assento "
        "sem soltar o peso e suba empurrando com os calcanhares.",
        "breathing": "Inspire descendo, solte o ar subindo.",
        "errors": "Não deixe os joelhos fecharem para dentro e não tire os calcanhares do chão.",
        "prep_speech": "Agachamento Livre com Cadeira. Jogue o quadril para trás, encoste de "
        "leve no assento sem relaxar o peso e suba pelos calcanhares. Cuidado "
        "para não deixar os joelhos fecharem para dentro.",
    },
    {
        "id": "flexao_inclinada",
        "block_key": "circuitA",
        "block_name": "Treino A",
        "sort_order": 2,
        "name": "Flexão Inclinada (Sofá ou Mesa)",
        "type": "reps",
        "reps": 10,
        "target_label": "8 a 12 repetições",
        "execution": "Mãos apoiadas em superfície firme e elevada (braço do sofá, mesa pesada ou "
        "parede), pouco mais abertas que os ombros. Corpo em linha reta da cabeça "
        "aos calcanhares. Leve o peito em direção ao apoio e empurre.",
        "breathing": "Inspire descendo, solte o ar ao empurrar.",
        "errors": "Não deixe o quadril cair forçando a lombar e não abra os cotovelos totalmente "
        "na linha dos ombros; mantenha-os a cerca de 45 graus para trás.",
        "prep_speech": "Flexão Inclinada no sofá ou mesa firme. Corpo em linha reta. Atenção "
        "para não deixar o quadril cair forçando a lombar, e mantenha os "
        "cotovelos apontando levemente para trás.",
    },
    {
        "id": "ponte_gluteo",
        "block_key": "circuitA",
        "block_name": "Treino A",
        "sort_order": 3,
        "name": "Ponte de Glúteo",
        "type": "reps",
        "reps": 12,
        "target_label": "12 a 15 repetições",
        "execution": "Deitado de costas no colchonete, joelhos dobrados, pés próximos ao "
        "quadril. Empurre o chão com os calcanhares e eleve o quadril até formar "
        "uma linha reta dos joelhos aos ombros, contraindo glúteos no topo por 1 "
        "segundo.",
        "breathing": "Solte o ar subindo o quadril, inspire descendo devagar.",
        "errors": "Não arqueie demais a lombar tentando subir além da linha dos ombros; a força "
        "deve vir dos glúteos e da parte de trás das coxas.",
        "prep_speech": "Ponte de Glúteo no colchonete. Empurre o chão com os calcanhares e "
        "contraia bem os glúteos no alto. Evite arquear demais a lombar.",
    },
    {
        "id": "prancha_joelhos",
        "block_key": "circuitA",
        "block_name": "Treino A",
        "sort_order": 4,
        "name": "Prancha Adaptada nos Joelhos",
        "type": "time",
        "duration_key": "plankTime",
        "duration": 25,
        "target_label": "20 a 30 segundos",
        "execution": "Antebraços no colchonete com cotovelos exatamente abaixo dos ombros e "
        "joelhos apoiados no chão. Corpo alinhado dos joelhos à cabeça, abdômen bem "
        "contraído e glúteos firmes. Olhe para o chão entre as mãos.",
        "breathing": "Respiração curta e contínua; nunca prenda a respiração.",
        "errors": "Não deixe a barriga despencar forçando a lombar e não levante a cabeça "
        "olhando para frente. Se sentir a lombar, pare e descanse.",
        "prep_speech": "Prancha Adaptada nos Joelhos. Cotovelos abaixo dos ombros, joelhos no "
        "colchonete e olhar para o chão. Não deixe a barriga despencar e continue "
        "respirando o tempo todo.",
        "mid_cue": "Abdômen travado, glúteos firmes e continue respirando!",
    },
    {
        "id": "polichinelo_sem_impacto",
        "block_key": "circuitA",
        "block_name": "Treino A",
        "sort_order": 5,
        "name": "Polichinelo Sem Impacto",
        "type": "time",
        "duration": 40,
        "target_label": "40 segundos",
        "execution": "Em pé, pés juntos. Dê um passo lateral com a perna direita enquanto sobe "
        "os dois braços acima da cabeça. Volte ao centro e repita imediatamente "
        "para a esquerda em ritmo constante.",
        "breathing": "Respiração fluida, acompanhando o ritmo do movimento.",
        "errors": "Evite fazer devagar demais ou bater o pé com força no chão; passo rápido, mas "
        "macio e sem saltos.",
        "prep_speech": "Polichinelo Sem Impacto por 40 segundos. Abra uma perna de cada vez "
        "subindo os braços em ritmo firme. Sem saltos e sem bater o pé com força "
        "no chão.",
        "mid_cue": "Metade do tempo! Mantenha o ritmo firme e constante.",
    },
]

CIRCUIT_B_EXERCISES: list[dict[str, Any]] = [
    {
        "id": "recuo_afundo",
        "block_key": "circuitB",
        "block_name": "Treino B",
        "sort_order": 1,
        "name": "Recuo / Afundo para Trás",
        "type": "reps",
        "reps": 16,
        "unilateral": True,
        "side_label": ["Perna direita", "Perna esquerda"],
        "target_label": "8 repetições cada perna",
        "execution": "Em pé, mãos na cintura ou uma mão na parede para equilíbrio. Dê um passo "
        "curto para trás e flexione os dois joelhos até o da frente ficar próximo a "
        "90 graus. Empurre com o calcanhar da frente para subir.",
        "breathing": "Inspire descendo, solte o ar subindo.",
        "errors": "Não deixe o joelho da frente cair para dentro nem inclinar o tronco para "
        "frente; mantenha a coluna reta.",
        "prep_speech": "Recuo para trás, 8 repetições cada perna. Pode apoiar uma mão na parede "
        "para equilíbrio. Atenção para não inclinar o tronco para a frente nem "
        "deixar o joelho cair para dentro.",
    },
    {
        "id": "superman",
        "block_key": "circuitB",
        "block_name": "Treino B",
        "sort_order": 2,
        "name": "Superman no Colchonete",
        "type": "reps",
        "reps": 10,
        "target_label": "10 a 12 repetições",
        "execution": "Deitado de bruços, braços esticados à frente e pernas estendidas. Contraia "
        "lombar e glúteos para elevar suavemente peito, braços e pernas alguns "
        "centímetros do chão por 1 segundo.",
        "breathing": "Solte o ar ao elevar, inspire ao descer.",
        "errors": "Não levante o queixo olhando para frente (olhe sempre para o colchonete) e "
        "não dê trancos tentando subir alto demais.",
        "prep_speech": "Superman no Colchonete. Deite-se de bruços e eleve suavemente peito, "
        "braços e pernas. Mantenha o olhar no colchonete e não dê trancos.",
    },
    {
        "id": "dead_bug",
        "block_key": "circuitB",
        "block_name": "Treino B",
        "sort_order": 3,
        "name": "Dead Bug / Inseto Morto",
        "type": "reps",
        "reps": 16,
        "unilateral": True,
        "side_label": ["Braço direito e perna esquerda", "Braço esquerdo e perna direita"],
        "target_label": "8 repetições cada lado",
        "execution": "Deitado de costas, braços retos para o teto e joelhos dobrados a 90 graus "
        "no ar. Pressione a lombar contra o colchonete. Estique braço direito para "
        "trás e perna esquerda à frente sem tocar o chão. Volte e alterne.",
        "breathing": "Solte o ar devagar enquanto estica braço e perna, inspire ao retornar.",
        "errors": "Não deixe a lombar descolar do chão formando um arco. Se arquear, desça menos "
        "a perna.",
        "prep_speech": "Dead Bug, o inseto morto, 8 de cada lado. Pressione bem a lombar contra "
        "o colchonete. Atenção para não deixar as costas formarem um arco quando "
        "a perna descer.",
    },
    {
        "id": "escalador_elevado",
        "block_key": "circuitB",
        "block_name": "Treino B",
        "sort_order": 4,
        "name": "Escalador Lento Elevado",
        "type": "time",
        "duration_key": "plankTime",
        "duration": 25,
        "target_label": "20 a 30 segundos",
        "execution": "Mãos apoiadas na largura dos ombros em um sofá firme ou cama estável, "
        "corpo inclinado em linha reta. Com abdômen travado, traga um joelho de "
        "cada vez em direção ao peito com controle.",
        "breathing": "Respiração contínua, soltando o ar ao trazer o joelho à frente.",
        "errors": "Não acelere dando saltinhos e não deixe o quadril subir demais ou afundar em "
        "direção ao apoio.",
        "prep_speech": "Escalador Lento Elevado no sofá firme. Traga um joelho de cada vez ao "
        "peito com controle. Não dê saltinhos e não deixe o quadril cair.",
        "mid_cue": "Abdômen firme, controle o movimento sem pressa!",
    },
    {
        "id": "marcha_joelho_alto",
        "block_key": "circuitB",
        "block_name": "Treino B",
        "sort_order": 5,
        "name": "Marcha Rápida com Joelho Alto",
        "type": "time",
        "duration": 45,
        "target_label": "45 segundos",
        "execution": "Em pé no colchonete, sem pular, mantenha sempre um pé no chão enquanto "
        "eleva o outro joelho até a linha da cintura, coordenando o movimento "
        "rápido dos braços.",
        "breathing": "Respiração ritmada e profunda, sem prender o ar no final.",
        "errors": "Não jogue o tronco para trás para subir o joelho e evite bater a sola do pé "
        "com força no chão.",
        "prep_speech": "Fechando a volta: Marcha Rápida com Joelho Alto por 45 segundos. Eleve "
        "os joelhos até a cintura sem pular e sem jogar o tronco para trás.",
        "mid_cue": "Metade do tempo! Mantenha os braços ativos e o tronco firme.",
    },
]
