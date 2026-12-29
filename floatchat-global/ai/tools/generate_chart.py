def generate_chart(rows, kind='scatter'):
    if kind not in {'scatter','profile','map'}:
        raise ValueError('Unsupported chart')
    axes = {'scatter':('timestamp','value'),'profile':('value','pressure_dbar'),'map':('longitude','latitude')}
    x,y = axes[kind]
    return {'kind':kind,'x':x,'y':y,'reverse_y':kind=='profile','points':[{x:r.get(x),y:r.get(y),'float_id':r.get('float_id'),'profile_id':r.get('profile_id')} for r in rows[:2000]],'truncated':len(rows)>2000}
