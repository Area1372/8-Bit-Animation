"""Export reference layers and sprite strips from the Python drawing code."""
from pathlib import Path
from art import carton, person, layers, blank, names, ladder, croc, sorrow, bike, hall_tile, climber

def main():
    root = Path(__file__).resolve().parent / 'assets'
    root.mkdir(exist_ok=True)
    for k, name in enumerate(names):
        bg, planes = layers(k)
        folder = root / f'{k:02d}_{name.replace(" ", "_")}'
        folder.mkdir(exist_ok=True)
        bg.save(folder / 'sky.png')
        for j, plane in enumerate(planes):
            plane.save(folder / f'layer_{j}.png')
    for who, poses in {
        'early': 'fall sneak reach crawl low idle run clasp throw duck',
        'snake': 'run drag push parry wade sneak low reach idle walk guard clasp throw duck',
        'ocelot': 'walk flourish',
        'major': 'walk flourish stun',
        'coat': 'walk idle reach',
        'captive': 'bound',
        'wounded': 'bound run wade duck parry kneel',
        'rider': 'ak seated passenger rocket',
        'patch': 'aim idle run hold low reach sneak walk guard parry strike throw stun clasp crawl duck',
        'boss': 'walk idle reach hold kneel guard strike parry stun',
        'guard': 'aim ak walk run ride idle stun down',
        'eva': 'ride idle walk',
        'dress': 'run idle salute'
    }.items():
        for pose in poses.split():
            strip = blank(76*12,60*4)
            for phase in range(4):
                for step in range(12):
                    strip.paste(person(who,pose,step,phase),(76*step,60*phase))
            strip.save(root / f'{who}_{pose}.png')
            if pose == 'flourish':
                timeline = blank(76*12,60*4)
                for i in range(48):
                    timeline.paste(person(who,pose,i//4,i%4),(76*(i%12),60*(i//12)))
                timeline.save(root / f'{who}_timeline.png')
    for kind,pose in [('snake','vault'),('wounded','plunge')]:
        strip=blank(76*31,60)
        for j in range(31):
            strip.paste(person(kind,pose,j,int(j/5)%4),(j*76,0))
        strip.save(root / f'{kind}_{pose}.png')
    carton().save(root / 'cardboard_box.png')
    croc.save(root / 'croc.png')
    strip = blank(76*12,60)
    for step in range(12):
        strip.paste(sorrow(step),(76*step,0))
    strip.save(root / 'sorrow.png')

    hall_tile().save(root / 'hall.png')
    trail=blank(128,84)
    bike(trail,60,79,44.16,False,solo=True,mounted=True)
    trail.save(root / 'eva_motorcycle.png')
    escape=blank(104,64)
    bike(escape,54,60,124.3)
    escape.save(root / 'eva_sidecar.png')
    for variant in (1,2):
        enemy=blank(104,64)
        bike(enemy,54,60,125,False,turn=2,enemy=variant)
        enemy.save(root / f'guard_sidecar_{variant}.png')
    rocket=blank(104,64)
    bike(rocket,54,60,139.1)
    rocket.save(root / 'eva_sidecar_rpg.png')
    steps=blank(48*11,60*2)
    for j in range(22):
        cel=climber(j/38,j).crop((56,24,104,84))
        steps.paste(cel,(48*(j%11),60*(j//11)))
    steps.save(root / 'snake_ascent.png')
    ladder(7.33).save(root / 'ladder.png')

if __name__ == '__main__':
    main()
