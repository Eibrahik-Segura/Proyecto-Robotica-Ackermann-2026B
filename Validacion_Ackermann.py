"""Hito 1: modelo bicicleta, integración RK4 y validación geométrica."""
import argparse
import csv
from pathlib import Path
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter, PillowWriter
from matplotlib.patches import Polygon

L, W, R_W = 0.60, 0.42, 0.10
H = 0.01
DELTA_MAX = np.deg2rad(30)
OUT = Path(__file__).resolve().parent / 'Resultados'

# q=(x,y,theta,delta), u=(v,nu). Orientación positiva antihoraria.
CASES = [
    ('Reposo', 3., 0., 0., 0.),
    ('Recta', 4., .30, 0., 0.),
    ('Curva izquierda', 4., .30, np.arctan(L/1.2), 0.),
    ('Curva derecha', 4., .30, -np.arctan(L/1.2), 0.),
    ('Dirección en reposo', 2., 0., 0., .20),
]

def f(q, v, nu):
    _, _, theta, delta = q
    return np.array([v*np.cos(theta), v*np.sin(theta), v*np.tan(delta)/L, nu])

def rk4(q, v, nu, h):
    k1 = f(q,v,nu)
    k2 = f(q+h*k1/2,v,nu)
    k3 = f(q+h*k2/2,v,nu)
    k4 = f(q+h*k3,v,nu)
    return q+h*(k1+2*k2+2*k3+k4)/6

def exact(t,v,d0,nu):
    # Solución geométrica independiente de RK4: recta, arco o dirección detenida.
    if v == 0:
        return np.column_stack((0*t,0*t,0*t,d0+nu*t))
    if nu != 0:
        raise ValueError('Referencia analítica disponible solo para dirección constante o v=0')
    w = v*np.tan(d0)/L
    if abs(w) < 1e-12:
        return np.column_stack((v*t,0*t,0*t,d0+0*t))
    R = v/w
    return np.column_stack((R*np.sin(w*t), R*(1-np.cos(w*t)), w*t, d0+0*t))

def simulate(case):
    name,T,v,d0,nu = case
    if max(abs(d0),abs(d0+nu*T)) > DELTA_MAX+1e-12:
        raise ValueError('Dirección fuera del límite de diseño')
    t = np.linspace(0,T,round(T/H)+1)
    q = np.zeros((len(t),4)); q[0,3] = d0
    for k,h in enumerate(np.diff(t)):
        q[k+1] = rk4(q[k],v,nu,h)
    ref = exact(t,v,d0,nu)
    err = np.abs(q-ref)
    ep = np.linalg.norm(q[:,:2]-ref[:,:2],axis=1)
    assert ep.max() < 1e-8 and err[:,2:].max() < 1e-8
    return dict(name=name,T=T,v=v,d0=d0,nu=nu,t=t,q=q,ref=ref,ep=ep,err=err)

def transform(pts, x,y,angle):
    c,s = np.cos(angle),np.sin(angle)
    return np.asarray(pts) @ np.array([[c,s],[-s,c]]) + [x,y]

def vehicle(ax,q,alpha=1.):
    x,y,th,d = q
    body = [[-.13,-.275],[.72,-.275],[.72,.275],[-.13,.275]]
    ax.add_patch(Polygon(transform(body,x,y,th),closed=True,fc='#9fb7c7',ec='#23465c',alpha=alpha,lw=1.3,zorder=4))
    for xpos in [0,L]:
        for ypos in [-W/2,W/2]:
            wheel_angle = 0.
            if xpos == L and abs(d)>1e-10:
                wheel_angle = np.arctan(np.tan(d)/(1-ypos*np.tan(d)/L))
            center=transform([[xpos,ypos]],x,y,th)[0]
            shape=[[-R_W,-.035],[R_W,-.035],[R_W,.035],[-R_W,.035]]
            ax.add_patch(Polygon(transform(shape,*center,th+wheel_angle),closed=True,fc='#24384a',ec='white',lw=.55,alpha=alpha,zorder=5))
    ax.plot(x,y,'o',color='#007e82',ms=4,alpha=alpha,zorder=6)
    ax.annotate('',xy=(x+.37*np.cos(th),y+.37*np.sin(th)),xytext=(x,y),arrowprops=dict(arrowstyle='->',color='#007e82',lw=1.7,alpha=alpha),zorder=6)

def setup(ax):
    ax.set_aspect('equal',adjustable='box'); ax.grid(alpha=.22); ax.set_xlabel('x [m]');ax.set_ylabel('y [m]')

def save(fig,name):
    fig.savefig(OUT/name,dpi=180,bbox_inches='tight',facecolor='white')

def plot_validation(data):
    fig,axs=plt.subplots(2,3,figsize=(13,8),layout='constrained');fig.suptitle('Validación cinemática | vehículo Ackermann',fontsize=17,fontweight='bold')
    for ax,c in zip(axs.flat,data):
        q,ref=c['q'],c['ref'];setup(ax)
        ax.plot(ref[:,0],ref[:,1],color='#d49a35',lw=3,label='Geometría')
        ax.plot(q[:,0],q[:,1],'--',color='#007e82',lw=1.7,label='RK4')
        vehicle(ax,q[0],.24);vehicle(ax,q[-1]);ax.set_title(c['name'],fontweight='bold')
        ax.set_xlim(-.65,max(1.05,q[:,0].max()+.95));ax.set_ylim(min(-.65,q[:,1].min()-.85),max(.65,q[:,1].max()+.85))
        ax.text(.02,.02,f"Final: ({q[-1,0]:.3f}, {q[-1,1]:.3f}) m\nθ = {np.rad2deg(q[-1,2]):.1f}°; δ = {np.rad2deg(q[-1,3]):.1f}°",transform=ax.transAxes,fontsize=9,va='bottom',bbox=dict(fc='white',ec='none',alpha=.9))
    ax=axs.flat[-1];ax.axis('off');ax.text(.07,.85,'Condiciones de validación',fontsize=14,fontweight='bold',transform=ax.transAxes)
    ax.text(.07,.73,'L = 0.60 m   |   h = 0.01 s\nPunto de referencia: eje trasero\nModelo ideal sin deslizamiento\nSólido: geometría; trazos: RK4\nPose inicial tenue; pose final opaca',va='top',fontsize=11,linespacing=1.6,transform=ax.transAxes)
    save(fig,'01_Validacion.png');return fig

def plot_signals(data):
    figs=[]
    for fields,labels,name,title in [([0,1,2,3],['x [m]','y [m]','θ [rad]','δ [rad]'],'02_Pose.png','Evolución de los estados'),(None,['v [m/s]','ν [rad/s]','θ̇ [rad/s]'],'03_Velocidades.png','Entradas y velocidad de giro'),('errors',['Error de posición [m]','Error de orientación [rad]','Error de dirección [rad]'],'04_Errores.png','Diferencia RK4 frente a la solución geométrica')]:
        fig,axs=plt.subplots(len(labels),1,figsize=(10,2.15*len(labels)+.7),sharex=True,layout='constrained');fig.suptitle(title,fontsize=15,fontweight='bold')
        for c in data:
            t,q=c['t'],c['q']; values= q.T if isinstance(fields,list) else ([np.full_like(t,c['v']),np.full_like(t,c['nu']),c['v']*np.tan(q[:,3])/L] if fields is None else [c['ep'],c['err'][:,2],c['err'][:,3]])
            for ax,val,label in zip(axs,values,labels):
                ax.plot(t,val,label=c['name']);ax.set_ylabel(label);ax.grid(alpha=.25)
        axs[0].legend(ncol=3,fontsize=8,loc='best');axs[-1].set_xlabel('Tiempo [s]');save(fig,name);figs.append(fig)
    return figs

def make_frames():
    fig,ax=plt.subplots(figsize=(9,4.3),layout='constrained');setup(ax)
    q=np.array([0.,0.,0.,np.arctan(L/1.2)]);vehicle(ax,q)
    ax.annotate('',xy=(L,-.39),xytext=(0,-.39),arrowprops=dict(arrowstyle='<->',color='#23384a'));ax.text(L/2,-.48,'L = 0.60 m',ha='center')
    ax.annotate('',xy=(-.26,W/2),xytext=(-.26,-W/2),arrowprops=dict(arrowstyle='<->',color='#23384a'));ax.text(-.29,0,'b = 0.42 m',rotation=90,ha='right',va='center')
    ax.plot([0,L],[0,0],'--',color='#466073',lw=1);ax.plot(L,0,'o',mfc='white',mec='#007e82',zorder=7)
    ax.annotate('B: eje trasero',xy=(0,0),xytext=(-.57,.45),arrowprops=dict(arrowstyle='->'),fontsize=10,zorder=10)
    ax.annotate('F: eje delantero',xy=(L,0),xytext=(.52,.55),arrowprops=dict(arrowstyle='->'),fontsize=10,zorder=10)
    ax.annotate('',xy=(L+.25*np.cos(q[3]),.25*np.sin(q[3])),xytext=(L,0),arrowprops=dict(arrowstyle='->',color='#c38420',lw=2),zorder=10);ax.text(.78,.16,'δ',color='#a36e16',fontsize=13)
    ax.plot(.30,0,'s',color='#c38420',zorder=7);ax.annotate('S: sensor (proyección)',xy=(.3,0),xytext=(.1,-.64),arrowprops=dict(arrowstyle='->'),fontsize=10,zorder=10)
    ax.annotate('',xy=(-.66,-.58),xytext=(-.9,-.58),arrowprops=dict(arrowstyle='->',color='#b34848'));ax.annotate('',xy=(-.9,-.34),xytext=(-.9,-.58),arrowprops=dict(arrowstyle='->',color='#00866e'));ax.text(-.66,-.63,'xW');ax.text(-.98,-.34,'yW');ax.text(-.97,-.73,'W')
    ax.text(.40,.04,'xB',color='#007e82',zorder=10);ax.annotate('',xy=(0,.30),xytext=(0,0),arrowprops=dict(arrowstyle='->',color='#007e82',lw=1.5),zorder=10);ax.text(.02,.28,'yB',color='#007e82',zorder=10)
    ax.set_xlim(-1.04,1.05);ax.set_ylim(-.8,.75);ax.set_title('Geometría del vehículo y sistemas de referencia',fontweight='bold');save(fig,'00_Marcos.png');plt.close(fig)

def make_animation(data,save_video):
    fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
    frames=[]
    for i,c in enumerate(data):
        frames.extend((i,k) for k in list(range(0,len(c['t']),5))+[len(c['t'])-1])
    def update(frame):
        i,k=frames[frame];c=data[i];q=c['q'];ax.clear();setup(ax)
        ax.set_xlim(-.65,2.1);ax.set_ylim(-1.55,1.55)
        ax.plot(c['ref'][:,0],c['ref'][:,1],'--',color='#b1a27f',label='Geometría esperada')
        ax.plot(q[:k+1,0],q[:k+1,1],color='#007e82',lw=2,label='RK4');vehicle(ax,q[0],.20);vehicle(ax,q[k]);ax.legend(loc='upper left',fontsize=8)
        ax.set_title(f"{i+1}/5 · {c['name']}  |  t = {c['t'][k]:.2f} s",fontweight='bold')
        ax.text(.02,.02,f"v = {c['v']:.2f} m/s   |   θ = {np.rad2deg(q[k,2]):.1f}°   |   δ = {np.rad2deg(q[k,3]):.1f}°",transform=ax.transAxes,fontsize=10,bbox=dict(fc='white',ec='#ddd'))
    anim=FuncAnimation(fig,update,frames=len(frames),interval=50,repeat=True,cache_frame_data=False)
    if save_video:
        if FFMpegWriter.isAvailable():
            anim.save(OUT/'05_Animacion.mp4',writer=FFMpegWriter(fps=20,bitrate=1600,codec='h264'),dpi=100)
        else:
            anim.save(OUT/'05_Animacion.gif',writer=PillowWriter(fps=20),dpi=80)
    return anim

def export_video(data):
    # Render independiente y rápido mediante Pillow. 10 fps, tiempo real aproximado.
    from PIL import Image, ImageDraw, ImageFont
    import shutil, subprocess
    size=(900,680); scale=172; ox,oy=240,355
    def point(p): return (int(ox+scale*p[0]),int(oy-scale*p[1]))
    def font(n):
        try: return ImageFont.truetype('DejaVuSans.ttf',n)
        except OSError: return ImageFont.load_default()
    f1,f2,f3=font(27),font(18),font(14)
    frames=[]; ff=shutil.which('ffmpeg'); process=None
    if ff:
        process=subprocess.Popen([ff,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','10','-i','-','-an','-c:v','libx264','-preset','fast','-pix_fmt','yuv420p',str(OUT/'05_Animacion.mp4')],stdin=subprocess.PIPE)
    for i,c in enumerate(data):
        q=c['q']; ids=list(range(0,len(q),10))
        if ids[-1]!=len(q)-1: ids.append(len(q)-1)
        for k in ids:
            im=Image.new('RGB',size,'white');draw=ImageDraw.Draw(im)
            draw.rectangle((0,0,900,92),fill='#10253d');draw.text((25,15),f'{i+1}/5 | {c["name"]}',fill='white',font=f1)
            draw.text((25,54),f't = {c["t"][k]:.2f} s   |   Modelo bicicleta (RK4)',fill='#b4dce0',font=f2)
            for a in np.arange(-1,4,.5):
                xx=point((a,0))[0]
                if 50<=xx<=850:
                    draw.line((xx,100,xx,610),fill='#e2e8ed');draw.text((xx-13,615),f'{a:g}',fill='#536273',font=f3)
            for b in np.arange(-1.4,1.5,.4):
                yy=point((0,b))[1]
                if 105<=yy<=610:
                    draw.line((50,yy,850,yy),fill='#e2e8ed');draw.text((10,yy-8),f'{b:.1f}',fill='#536273',font=f3)
            draw.line((50,oy,850,oy),fill='#91a3af',width=2);draw.line((ox,100,ox,610),fill='#91a3af',width=2)
            draw.text((852,oy-20),'x [m]',fill='#536273',font=f3);draw.text((ox+8,102),'y [m]',fill='#536273',font=f3)
            ref=[point(p) for p in c['ref'][:,:2]]; path=[point(p) for p in q[:k+1,:2]]
            if len(ref)>1:draw.line(ref,fill='#c3a36a',width=5)
            if len(path)>1:draw.line(path,fill='#007e82',width=4)
            x,y,theta,delta=q[k]
            poly=transform([[-.13,-.275],[.72,-.275],[.72,.275],[-.13,.275]],x,y,theta)
            draw.polygon([point(p) for p in poly],fill='#9fb7c7',outline='#23465c',width=2)
            for xp in [0,L]:
                for yp in [-W/2,W/2]:
                    angle=np.arctan(np.tan(delta)/(1-yp*np.tan(delta)/L)) if xp==L else 0.
                    center=transform([[xp,yp]],x,y,theta)[0]
                    wheel=transform([[-R_W,-.035],[R_W,-.035],[R_W,.035],[-R_W,.035]],*center,theta+angle)
                    draw.polygon([point(p) for p in wheel],fill='#24384a',outline='white',width=1)
            px,py=point((x,y));draw.ellipse((px-5,py-5,px+5,py+5),fill='#007e82')
            end=point((x+.40*np.cos(theta),y+.40*np.sin(theta)));draw.line(((px,py),end),fill='#007e82',width=4)
            draw.text((25,647),f'v = {c["v"]:.2f} m/s   |   theta = {np.rad2deg(theta):.1f}°   |   delta = {np.rad2deg(delta):.1f}°',fill='#10253d',font=f2)
            if process:process.stdin.write(im.tobytes())
            else:frames.append(im)
    if process:
        process.stdin.close()
        if process.wait()!=0: raise RuntimeError('FFmpeg no pudo exportar el video')
    else:frames[0].save(OUT/'05_Animacion.gif',save_all=True,append_images=frames[1:],duration=100,loop=0)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--guardar',action='store_true',help='Generar video MP4 (requiere ffmpeg) o GIF');parser.add_argument('--sin-ventanas',action='store_true');args=parser.parse_args()
    if args.sin_ventanas: plt.switch_backend('Agg')
    OUT.mkdir(exist_ok=True);data=[simulate(case) for case in CASES]
    with (OUT/'Validacion.csv').open('w',newline='',encoding='utf-8') as file:
        writer=csv.writer(file);writer.writerow(['caso','v_m_s','delta0_rad','nu_rad_s','T_s','x_ref_m','y_ref_m','theta_ref_rad','delta_ref_rad','x_RK4_m','y_RK4_m','theta_RK4_rad','delta_RK4_rad','error_pos_max_m','error_theta_max_rad','error_delta_max_rad'])
        for c in data:
            writer.writerow([c['name'],c['v'],c['d0'],c['nu'],c['T'],*c['ref'][-1],*c['q'][-1],c['ep'].max(),c['err'][:,2].max(),c['err'][:,3].max()]);print(c['name'],c['q'][-1],f"error posición máximo={c['ep'].max():.3e}")
    with (OUT/'Series_temporales.csv').open('w',newline='',encoding='utf-8') as file:
        writer=csv.writer(file);writer.writerow(['caso','t_s','x_m','y_m','theta_rad','delta_rad','v_m_s','nu_rad_s','error_pos_m','error_theta_rad','error_delta_rad'])
        for c in data:
            for t,q,ep,e in zip(c['t'],c['q'],c['ep'],c['err']):writer.writerow([c['name'],t,*q,c['v'],c['nu'],ep,e[2],e[3]])
    make_frames();plot_validation(data);plot_signals(data)
    if args.guardar: export_video(data)
    anim=make_animation(data,False) if not args.sin_ventanas else None
    if not args.sin_ventanas:plt.show()
    else:plt.close('all')

if __name__=='__main__':main()
