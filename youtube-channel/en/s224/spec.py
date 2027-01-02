TITLE="Jump into a hole through the Earth: how long until the other side? 🌍 #physics #puzzle"
DESC="""A hole goes straight through the middle of the Earth, and you jump in. You fall faster and faster, and in the middle you're doing about 22,000 miles per hour (35,700 km/h). From there on, the bigger part of the Earth is behind you and pulls you back. So you get slower and slower, and reach the other side with no speed left, after 38 minutes.

A straight tunnel between any two places takes almost as long, between 38 and 42 minutes. The shorter tunnels are less steep, so you're slower. London to New York: 42 minutes, without an engine.

Of course it only works without air in the tunnel and without friction at the walls. And the long hole has to go from pole to pole, or the spinning Earth pushes you against the wall.

Check it yourself (Python):

R, core = 6371e3, 3480e3      # Earth and its core, radius in meters
x, v, t, dt = R, 0.0, 0.0, 0.1
while t == 0 or min(v, 0):
    g = 10.2 * min(1, abs(x) / core)      # almost the same pull down to the core, then less and less
    v -= g * dt * x / abs(x)
    x += v * dt
    t += dt
print(round(t / 60), "minutes")

The animation uses the measured density of the Earth (the PREM model): 38 minutes and 11 seconds. Source: Alexander Klotz, "The Gravity Tunnel in a Non-Uniform Earth", https://arxiv.org/abs/1308.1342"""
TAGS=["hole through the earth","fall through the earth","gravity tunnel","gravity train","what if","physics","math","puzzle","gravity","earth","earth core","guess the answer","did you know","science","shorts"]
CARD=("Fall through the Earth:","how long does it take?"); CROP=(230,690,640); HOOK=("Jump in:","*how long?*")
LINE="Subscribe for tomorrow: a hole through the Earth!"
BONUS=("Now the same jump on the Moon. It's almost four times as small as the Earth. Is the fall to the other side shorter or longer?","Longer! About 54 minutes. The way is shorter, but the Moon pulls six times more weakly, so you never get really fast.")
PLAN="a hole through the Earth"
ZH=("跳进一个笔直穿过地球的洞，多久能从另一头出来？","38 分钟！越掉越快，到地心时每小时 3.5 万公里。过了地心，身后的地球又把你往回拉，到另一头正好停下。没抓住洞口，就会一路掉回来。任何笔直的隧道都差不多这么久：伦敦到纽约 42 分钟，不用发动机。（洞里没有空气）")
LOC=["Saltas a un agujero que atraviesa la Tierra: ¿cuánto tardas en salir al otro lado? 🌍","Você pula num buraco que atravessa a Terra: quanto tempo até sair do outro lado? 🌍","Tu sautes dans un trou à travers la Terre : combien de temps jusqu'à l'autre côté ? 🌍","Sprung in ein Loch quer durch die Erde: Wie lange bis zur anderen Seite? 🌍","Salti in un buco che attraversa la Terra: quanto ci metti a uscire dall'altra parte? 🌍","Lompat ke lubang yang menembus Bumi: berapa lama sampai ke sisi lain? 🌍","Dünyayı delip geçen bir deliğe atla: Öbür tarafa kaç dakikada çıkarsın? 🌍","Прыгаешь в дыру сквозь всю Землю: сколько лететь до другой стороны? 🌍","地球を貫く穴に飛び込むと、反対側まで何分？🌍","धरती के आर-पार छेद में कूदो: दूसरी तरफ़ पहुँचने में कितना समय लगेगा? 🌍"]
