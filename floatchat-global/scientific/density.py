def density(absolute_salinity, conservative_temperature, pressure):
    import gsw
    return gsw.rho(absolute_salinity, conservative_temperature, pressure)

def sigma0(absolute_salinity, conservative_temperature):
    import gsw
    return gsw.sigma0(absolute_salinity, conservative_temperature)
