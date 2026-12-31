from lugares import *
s = skia.Surface(2100, 1800); c = s.getCanvas(); c.clear(C("#B3213A"))
for i, f in enumerate([eucla, japao, darwin, brisbane, adelaide, sydney, fiji, nz, chatham, interroga, natal, base]):
    with At(c, 270 + (i % 4) * 520, 520 + (i // 4) * 580, .78): f(c, 1.3, .9); f is fiji and fiji_linha(c, 1.3, 1)
s.makeImageSnapshot().save("prova.png", skia.kPNG)
