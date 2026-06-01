import math
import numpy
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


def scatter_plot():
    #Rectangular
    p = [[18.0, 10.05, 10.04, 4.873], [8.14, 20.07, 19.63, 7.709], [41.42, 9.97, 9.95, 34.712]] #[mm, mm, mm, g]
    m_p = []
    for i in range(len(p)):
        m_p.append(p[i][3])
    delta_m_p = 0.001 #[g]
    V_p = []
    for i in range(len(p)):
        V_p.append(round(p[i][0]*p[i][1]*p[i][2], 2))
    print("Volume Rectangular ", V_p)
    delta_V_p = []
    for i in range(len(p)):
        delta_V_p.append(round(((((0.05/p[i][0])**2)+((0.05/p[i][1])**2)+((0.05/p[i][2])**2))**0.5)*V_p[i], 2))
    print("Volume error Rectangular ", delta_V_p)
    d_p = []
    for i in range(len(p)):
        d_p.append(round((p[i][3]/V_p[i])*1000000, 2))
    print("Density Rectangular: ", d_p, "\n")
    m_p = numpy.array(m_p)
    V_p = numpy.array(V_p)
    delta_V_p = numpy.array(delta_V_p)

    #Cylinder
    c = [[19.78, 19.83, 15.661], [20.23, 11.96, 5.825], [19.51, 5.98, 1.467], [125.38, 6.45, 29.406], [16.31, 10.45, 10.703], [37.53, 9.95, 24.664]] #[mm, mm, g]
    V_c = []
    m_c = []
    for i in range(len(c)):
        m_c.append(c[i][2])
    for i in range(len(c)):
        V_c.append(round((c[i][0]*c[i][1]*c[i][1]*math.pi/4), 2))
    print("Volume Cylinder ", V_c)
    delta_V_c = []
    for i in range(len(c)):
        delta_V_c.append(round(((((0.05/c[i][0])**2)+((2*(0.05/c[i][1]))**2))**0.5)*V_c[i], 2))
    print("Volume error Cylinder ", delta_V_c)
    d_c = []
    for i in range(len(m_c)):
        d_c.append(round((m_c[i]/V_c[i])*1000000, 2))
    print("Density Cylinder: ", d_c, "\n")
    m_c = numpy.array(m_c)
    V_c = numpy.array(V_c)
    delta_V_c = numpy.array(delta_V_c)

    #sphere
    s = [[8.00, 2.083], [12.70, 8.361], [14.28, 11.882], [18.25, 24.826], [22.22, 44.795]] #[mm, g]
    V_s = []
    m_s = []
    for i in range(len(s)):
        m_s.append(s[i][1])
    for i in range(len(s)):
        V_s.append( round(((4/3)*math.pi*(s[i][0]/2)**3), 2) )
    print("Volume sphere: ", V_s)
    delta_s = 0.01
    delta_V_s = []
    for i in range(len(s)):
        delta_V_s.append( round((V_s[i]*(3*(delta_s/s[i][0]))), 2) )
    print("Volume error sphere: ", delta_V_s)
    d_s = []
    for i in range(len(s)):
        d_s.append(round((s[i][1]/V_s[i])*1000000, 2))
    print("Density sphere: ", d_s)
    m_s = numpy.array(m_s)
    V_s = numpy.array(V_s)
    delta_V_s = numpy.array(delta_V_s)

    plt.errorbar(m_p, V_p/1000, yerr=delta_V_p/1000, xerr=0.001, fmt='co', label="Rectangular")

    plt.errorbar(m_c, V_c/1000, yerr=delta_V_c/1000, xerr=0.001, fmt='bo', label="Cylinder")

    plt.errorbar(m_s, V_s/1000, yerr=delta_V_s/1000, xerr=0.001, fmt='mo', label="Sphere")

    plt.errorbar(28.603, ((2*(3**0.5)*((14.92/2)**2)*17.57)/1000), yerr=(((2*(3**0.5)*((14.92/2)**2)*17.57)*((0.01/17.57)**2+(2*(0.01/14.92)**2))**0.5)/1000), xerr=0.001, fmt="o", label="Prism")

    plt.xlabel("Mass [g]")
    plt.ylabel("Volume [cm^3]")
    plt.legend(loc="upper right")
    plt.title("Scatter Plot (m, V)")
#    plt.savefig("C:\\Users\\Samuel\\Desktop\\1", dpi=300, bbox_inches="tight")
    plt.show()

#[Best fit]
def best_fit():
    #Steel
    acciaio_V = []
    acciaio_m = []
    acc_delta = []
    #Brass
    ottone_V = []
    ottone_m = []
    ott_delta = []
    #Aluminum
    alluminio_V = []
    alluminio_m = []
    all_delta = []

    #Rectangular
    p = [[18.0, 10.05, 10.04, 4.873], [8.14, 20.07, 19.63, 7.709], [41.42, 9.97, 9.95, 34.712]] #[mm, mm, mm, g]
    m_p = []
    for i in range(len(p)):
        m_p.append(p[i][3])
    delta_m_p = 0.001 #[g]
    V_p = []
    for i in range(len(p)):
        V_p.append(round(p[i][0]*p[i][1]*p[i][2], 2))
    print("Volume Rectangular ", V_p)
    delta_V_p = []
    for i in range(len(p)):
        delta_V_p.append(round(((((0.05/p[i][0])**2)+((0.05/p[i][1])**2)+((0.05/p[i][2])**2))**0.5)*V_p[i], 2))
    print("Volume error Rectangular ", delta_V_p)
    d_p = []
    for i in range(len(p)):
        d_p.append(round((p[i][3]/V_p[i])*1000000, 2))
    print("Density Rectangular: ", d_p, "\n")
    for i in range(len(d_p)):
        if d_p[i] < 7000:
            alluminio_m.append(m_p[i])
            alluminio_V.append(V_p[i])
            all_delta.append(delta_V_p[i])
        if d_p[i] < 8000 and d_p[i] > 7000:
            acciaio_m.append(m_p[i])
            acciaio_V.append(V_p[i])
            acc_delta.append(delta_V_p[i])
        if d_p[i] > 8000:
            ottone_m.append(m_p[i])
            ottone_V.append(V_p[i])
            ott_delta.append(delta_V_p[i])

    #Cylinder
    c = [[19.78, 19.83, 15.661], [20.23, 11.96, 5.825], [19.51, 5.98, 1.467], [125.38, 6.45, 29.406], [16.31, 10.45, 10.703], [37.53, 9.95, 24.664]] #[mm]
    V_c = []
    m_c = []
    for i in range(len(c)):
        m_c.append(c[i][2])
    m_c.append(28.603) # --- Exagonal prism mass ---
    for i in range(len(c)):
        V_c.append(round((c[i][0]*c[i][1]*c[i][1]*math.pi/4), 2))
    V_c.append(2*(3**0.5)*((14.92/2)**2)*17.57) # --- Exagonal prism volume ---
    print("Volume Cylinder ", V_c)
    delta_V_c = []
    for i in range(len(c)):
        delta_V_c.append(round(((((0.05/c[i][0])**2)+((2*(0.05/c[i][1]))**2))**0.5)*V_c[i], 2))
    delta_V_c.append((2*(3**0.5)*((14.92/2)**2)*17.57)*((0.01/17.57)**2+(2*(0.01/14.92)**2))**0.5) # --- Exagonal prism volume error ---
    print("Volume error Cylinder ", delta_V_c)
    d_c = []
    for i in range(len(m_c)):
        d_c.append(round((m_c[i]/V_c[i])*1000000, 2))
    print("Density Cylinder: ", d_c, "\n")
    for i in range(len(d_c)):
        if d_c[i] < 7000:
            alluminio_m.append(m_c[i])
            alluminio_V.append(V_c[i])
            all_delta.append(delta_V_c[i])
        if d_c[i] < 8000 and d_c[i] > 7000:
            acciaio_m.append(m_c[i])
            acciaio_V.append(V_c[i])
            acc_delta.append(delta_V_c[i])
        if d_c[i] > 8000:
            ottone_m.append(m_c[i])
            ottone_V.append(V_c[i])
            ott_delta.append(delta_V_c[i])

    s = [[8.00, 2.083], [12.70, 8.361], [14.28, 11.882], [18.25, 24.826], [22.22, 44.795]] #[mm, g]
    V_s = []
    m_s = []
    for i in range(len(s)):
        m_s.append(s[i][1])
    for i in range(len(s)):
        V_s.append( round(((4/3)*math.pi*(s[i][0]/2)**3), 2) )
    print("Volume sphere: ", V_s)
    delta_s = 0.01
    delta_V_s = []
    for i in range(len(s)):
        delta_V_s.append( round((V_s[i]*(3*(delta_s/s[i][0]))), 2) )
    print("Volume error sphere: ", delta_V_s)
    d_s = []
    for i in range(len(s)):
        d_s.append(round((s[i][1]/V_s[i])*1000000, 2))
    print("Density sphere: ", d_s, "\n")
    for i in range(len(d_s)):
        if d_s[i] < 7000:
            alluminio_m.append(m_s[i])
            alluminio_V.append(V_s[i])
            all_delta.append(delta_V_s[i])
        if d_s[i] < 8000 and d_s[i] > 7000:
            acciaio_m.append(m_s[i])
            acciaio_V.append(V_s[i])
            acc_delta.append(delta_V_s[i])
        if d_s[i] > 8000:
            ottone_m.append(m_s[i])
            ottone_V.append(V_s[i])
            ott_delta.append(delta_V_s[i])

    alluminio_m = numpy.array(alluminio_m)
    alluminio_V = numpy.array(alluminio_V)
    all_delta = numpy.array(all_delta)
    acciaio_m = numpy.array(acciaio_m)
    acciaio_V = numpy.array(acciaio_V)
    acc_delta = numpy.array(acc_delta)
    ottone_m = numpy.array(ottone_m)
    ottone_V = numpy.array(ottone_V)
    ott_delta = numpy.array(ott_delta)

    def modello_Density(x, d, q):
        return (d)*x+q

    valori_all, matrice_err_all = curve_fit(modello_Density, alluminio_m, alluminio_V/1000, sigma=all_delta/1000, absolute_sigma=True)
    valori_acc, matrice_err_acc = curve_fit(modello_Density, acciaio_m, acciaio_V/1000, sigma=acc_delta/1000, absolute_sigma=True)
    valori_ott, matrice_err_ott = curve_fit(modello_Density, ottone_m, ottone_V/1000, sigma=ott_delta/1000, absolute_sigma=True)

    print(f"Aluminum density function: m = ({round(((1/valori_all[0])), 2)}+/-{round((numpy.sqrt(matrice_err_all[0][0])/valori_all[0]**2), 3)})[g/cm3]V+({round(valori_all[1], 2)}+/-{round(numpy.sqrt(matrice_err_all[1][1]), 2)})[g]")
    print(f"Steel density function: m = ({round(((1/valori_acc[0])), 2)}+/-{round((numpy.sqrt(matrice_err_acc[0][0])/valori_acc[0]**2), 3)})[g/cm3]V+({round(valori_acc[1], 2)}+/-{round(numpy.sqrt(matrice_err_acc[1][1]),2)})[g]")
    print(f"Brass density function: m = ({round(((1/valori_ott[0])), 2)}+/-{round((numpy.sqrt(matrice_err_ott[0][0])/valori_ott[0]**2), 3)})[g/cm3]V+({round(valori_ott[1], 2)}+/-{round(numpy.sqrt(matrice_err_ott[1][1]),2)})[g]")

    plt.errorbar(alluminio_m, alluminio_V/1000, yerr=all_delta/1000, xerr=0.001, fmt='co', label="Aluminum")
    plt.plot(numpy.linspace(0, 50, 1000), modello_Density(numpy.linspace(0, 50, 1000), valori_all[0], valori_all[1]), 'c--', label="Aluminum fit")

    plt.errorbar(acciaio_m, acciaio_V/1000, yerr=acc_delta/1000, xerr=0.001, fmt='bo', label="Steel")
    plt.plot(numpy.linspace(0, 50, 1000), modello_Density(numpy.linspace(0, 50, 1000), valori_acc[0], valori_acc[1]), 'b--', label="Steel fit")

    plt.errorbar(ottone_m, ottone_V/1000, yerr=ott_delta/1000, xerr=0.001, fmt='mo', label="Brass")
    plt.plot(numpy.linspace(0, 50, 1000), modello_Density(numpy.linspace(0, 50, 1000), valori_ott[0], valori_ott[1]), 'm--', label="Brass fit")
    plt.xlabel("Mass [g]")
    plt.ylabel("Volume [cm^3]")
    plt.legend(loc="upper right")
    plt.title("Best Fit Density (m, V)")
#    plt.savefig("C:\\Users\\Samuel\\Desktop\\2", dpi=300, bbox_inches="tight")
    plt.show()

#[Legge di Potenza delle sphere]
def sphere():
    s = [[8.00, 2.083], [12.70, 8.361], [14.28, 11.882], [18.25, 24.826], [22.22, 44.795]] #[mm, g]
    r_s = []
    m_s = []
    for i in range(len(s)):
        r_s.append(s[i][0]/2)
    r_s = numpy.array(r_s)
    for i in range(len(s)):
        m_s.append(s[i][1])
    m_s = numpy.array(m_s)

    def leggepotenza(a, b):
        return b*(a**(1/3))

    valori_acc, matrice_err_acc = curve_fit(leggepotenza, m_s, r_s/10, sigma=0.01, absolute_sigma=True)
    print(f"Density: ({round((1/(valori_acc[0]**3)*(3/4)/math.pi), 2)}+/-{round( 3 * (1/(valori_acc[0]**3)*(3/4)/math.pi) * (numpy.sqrt(matrice_err_acc[0][0]) / valori_acc[0]), 2)})")

    plt.errorbar(m_s, r_s/10, xerr=0.001, yerr=0.01, fmt='o', label="Sphere")
    plt.plot(numpy.linspace(0, 80, 1000), leggepotenza(numpy.linspace(0, 80, 1000), valori_acc[0]), 'c--', label="Fit sphere")
    plt.xlabel("Mass [g]")
    plt.ylabel("Radius [cm]")
    plt.legend(loc="upper right")
    plt.title("Power law for spheres")
#    plt.savefig("C:\\Users\\Samuel\\Desktop\\3", dpi=300, bbox_inches="tight")
    plt.show()

scatter_plot()
best_fit()
sphere()