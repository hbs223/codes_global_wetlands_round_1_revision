


def get_gn_or_gr(model_id):
    if model_id == 'CNRM_CM6_1':
        return 'gr'
    elif model_id == 'GFDL_ESM4':
        return 'gr1'
    else:
        return 'gn'






