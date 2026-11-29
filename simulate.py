"""Reproduce the Brusselator simulations, figures, and numerical checks.

Run: python simulate.py
Only numpy, scipy, and matplotlib are needed. Outputs are relative to this file.
"""
from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR', '/tmp/brusselator-mpl')
import csv
import json
import platform
import numpy as np
import scipy
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'results'
FIG = ROOT / 'figures'
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)


def rhs(t, z, a, b):
    x, y = z
    reaction = a*x*x*y
    return [1-(b+1)*x+reaction, b*x-reaction]


def trajectory(b, initial, final_time, a=1., rtol=1e-9, atol=1e-12,
               max_step=.3, method='DOP853', events=False):
    """Integrate the original nonlinear equations, optionally finding x extrema."""
    def maximum(t, z):
        return rhs(t, z, a, b)[0]
    maximum.direction = -1
    def minimum(t, z):
        return rhs(t, z, a, b)[0]
    minimum.direction = 1
    sol = solve_ivp(lambda t, z: rhs(t, z, a, b), (0, final_time), initial,
                    method=method, rtol=rtol, atol=atol, max_step=max_step,
                    dense_output=True, events=[maximum, minimum] if events else None)
    if not sol.success:
        raise RuntimeError(sol.message)
    if np.min(sol.y) <= 0 or not np.isfinite(sol.y).all():
        raise RuntimeError('Invalid concentration in trajectory')
    return sol


def measure(b, initial=None, a=1., rtol=1e-9, atol=1e-12,
            max_step=.3, method='DOP853'):
    """Discard a long transient; verify stability of late-cycle measurements.

    Extrema are located as roots of dx/dt, avoiding sampling-grid bias.
    Compare two consecutive 200-unit windows and within-window amplitudes.
    Require relative amplitude and period agreement < 1e-6; otherwise extend.
    """
    mu = b-1-a
    if mu <= 0:
        raise ValueError('Limit-cycle measurement requires b > 1+a')
    initial = [1.05, b/a] if initial is None else initial
    options = dict(a=a, rtol=rtol, atol=atol, max_step=max_step, method=method)
    burn = max(400., 24./mu)
    transient = trajectory(b, initial, burn, **options)
    z = transient.y[:, -1]
    previous = None
    for window in range(12):
        sol = trajectory(b, z, 200., events=True, **options)
        maxima, minima = sol.y_events
        if min(len(maxima), len(minima)) < 20:
            raise RuntimeError('Too few complete cycles')
        hi, lo = maxima[:, 0], minima[:, 0]
        amplitude = (np.mean(hi)-np.mean(lo))/2
        period = np.mean(np.diff(sol.t_events[0]))
        drift = abs((np.mean(hi[-10:])-np.mean(lo[-10:])) /
                    (np.mean(hi[:10])-np.mean(lo[:10])) - 1)
        if previous is not None:
            achange = abs(amplitude/previous[0]-1)
            tchange = abs(period/previous[1]-1)
            if max(drift, achange, tchange) < 1e-6:
                result = dict(b=float(b), mu=float(mu), amplitude=float(amplitude),
                              amplitude_squared=float(amplitude**2), period=float(period),
                              xmin=float(np.mean(lo)), xmax=float(np.mean(hi)),
                              transient_time=float(burn+window*200),
                              amplitude_window_relative_change=float(achange),
                              amplitude_within_window_drift=float(drift),
                              period_window_relative_change=float(tchange),
                              period_std=float(np.std(np.diff(sol.t_events[0]))))
                return result, sol
        previous = amplitude, period
        z = sol.y[:, -1]
    raise RuntimeError(f'No convergence for b={b}')


def fit_scaling(rows, cutoff):
    r = [x for x in rows if x['mu'] <= cutoff+1e-10]
    mu = np.array([x['mu'] for x in r])
    a2 = np.array([x['amplitude_squared'] for x in r])
    slope, intercept = np.polyfit(mu, a2, 1)
    pred = slope*mu+intercept
    exponent = np.polyfit(np.log(mu), np.log(np.sqrt(a2)), 1)[0]
    return dict(n=len(r), mu_min=float(mu.min()), mu_max=float(mu.max()),
                slope=float(slope), intercept_at_b2=float(intercept),
                extrapolated_threshold=float(2-intercept/slope),
                r_squared=float(1-np.sum((pred-a2)**2)/np.sum((a2-a2.mean())**2)),
                log_log_exponent=float(exponent))


def main():
    grid = np.unique(np.round(np.r_[.002,.004,.006,.008,np.arange(.01,.201,.01)], 6))
    rows, cycles = [], {}
    for mu in grid:
        row, sol = measure(2+mu)
        rows.append(row)
        cycles[round(2+mu, 6)] = sol
        print(f"b={2+mu:.3f} A={row['amplitude']:.9f} T={row['period']:.9f}", flush=True)
    with (OUT/'amplitudes.csv').open('w') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    fits = {str(c): fit_scaling(rows, c) for c in [.01,.02,.05,.2]}
    checks = []
    for b in [2.002,2.01,2.2]:
        base = next(r for r in rows if abs(r['b']-b)<1e-9)
        accurate, _ = measure(b, rtol=1e-11, atol=1e-14, max_step=.15)
        outside, _ = measure(b, initial=[1.8,b])
        checks.append(dict(b=b,
            tighter_amplitude_relative_difference=abs(accurate['amplitude']/base['amplitude']-1),
            tighter_period_relative_difference=abs(accurate['period']/base['period']-1),
            other_initial_amplitude_relative_difference=abs(outside['amplitude']/base['amplitude']-1),
            other_initial_period_relative_difference=abs(outside['period']/base['period']-1)))
    reference, _ = measure(2.2, method='Radau', max_step=.2)
    base = rows[-1]
    solver_check = dict(method='Radau', b=2.2,
        amplitude_relative_difference=abs(reference['amplitude']/base['amplitude']-1),
        period_relative_difference=abs(reference['period']/base['period']-1))
    assert max(v for r in checks for k,v in r.items() if k!='b') < 1e-5
    assert solver_check['amplitude_relative_difference'] < 1e-5
    assert solver_check['period_relative_difference'] < 1e-5
    stable = []
    for z in [[1.05,1.8],[1.8,1.8],[.6,2.4]]:
        s = trajectory(1.8,z,400)
        err = float(np.linalg.norm(s.y[:,-1]-[1,1.8]))
        stable.append(dict(initial=z, final_distance=err))
        assert err < 1e-7
    summary = dict(a=1, analytical_threshold=2, analytical_period=2*np.pi,
                   fits=fits, numerical_checks=checks, independent_solver=solver_check,
                   stable_equilibrium_checks=stable,
                   versions=dict(python=platform.python_version(),numpy=np.__version__,
                                 scipy=scipy.__version__,matplotlib=matplotlib.__version__))
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2))

    print(json.dumps(summary,indent=2),flush=True)
    make_figures(rows, cycles, fits)


def make_figures(rows, cycles, fits):
    plt.rcParams.update({'font.size':11, 'axes.spines.top':False,
                         'axes.spines.right':False, 'savefig.dpi':200})
    blue, orange = '#196B9B', '#C15A1B'
    figs = []
    def save(fig, name):
        fig.savefig(FIG/f'{name}.png',bbox_inches='tight')
        fig.savefig(FIG/f'{name}.pdf',bbox_inches='tight')
        figs.append((fig,name))
    for b in [1.8,2.2]:
        fig, ax = plt.subplots(figsize=(7,5.5),layout='constrained')
        x,y = np.meshgrid(np.linspace(.35,2.55,27),np.linspace(.7,3.4,25))
        dx,dy = rhs(0,[x,y],1,b)
        norm=np.hypot(dx,dy)
        ax.quiver(x,y,dx/(norm+1e-15),dy/(norm+1e-15),color='#CBD3D8',alpha=.8,
                  pivot='mid',scale=36)
        for z,color,label in [([1.05,b],blue,'Start near equilibrium'),
                              ([1.8,b],orange,'Start farther away')]:
            sol=trajectory(b,z,180)
            ts=np.linspace(0,180,12000)
            ax.plot(*sol.sol(ts),color=color,lw=1.15,label=label)
            ax.scatter(*z,color=color,s=30,zorder=5)
            np.savetxt(OUT/f'trajectory_b{b}_{label.split()[1]}.csv',
                       np.column_stack([ts,sol.sol(ts).T]),delimiter=',',
                       header='t,x,y',comments='')
        if b>2:
            t=np.linspace(180,180+rows[-1]['period'],500)
            ax.plot(*cycles[b].sol(t),color='#20242A',lw=2.3,label='Settled limit cycle')
        ax.scatter(1,b,marker='x',color='black',s=80,zorder=6,label='Equilibrium')
        ax.set(xlabel='Concentration x',ylabel='Concentration y',
               title=f"b = {b}: "+('decay to equilibrium' if b<2 else 'approach a stable limit cycle'),
               xlim=(.35,2.55),ylim=(.7,3.4))
        ax.legend(fontsize=9,loc='upper right')
        save(fig,f'0{1 if b<2 else 2}_phase_b{b}')
    fig,axes=plt.subplots(2,1,figsize=(9,6),sharex=True,layout='constrained')
    for ax,b,color in zip(axes,[1.8,2.2],[blue,orange]):
        s=trajectory(b,[1.1,b],180)
        t=np.linspace(0,180,6000)
        ax.plot(t,s.sol(t)[0],color=color,lw=1.3)
        ax.axhline(1,color='gray',ls='--',lw=.8)
        ax.set(ylabel='Concentration x',title=f'b = {b}',ylim=(.4,1.9))
    axes[-1].set_xlabel('Time (scaled units)')
    fig.suptitle('Damped oscillations below threshold; sustained oscillations above')
    save(fig,'03_time_series')
    bs=np.array([r['b'] for r in rows]); amps=np.array([r['amplitude'] for r in rows])
    periods=np.array([r['period'] for r in rows])
    fit=fits['0.02']
    fig,axes=plt.subplots(1,2,figsize=(10,4.5),layout='constrained')
    for ax,limit in zip(axes,[2.205,2.022]):
        ax.scatter(bs,amps**2,color=blue,s=24,label='Measured settled cycles')
        line=np.linspace(2,limit,100)
        ax.plot(line,fit['slope']*(line-2)+fit['intercept_at_b2'],color=orange,
                ls='--',label='Linear fit using b = 2.002–2.020')
        ax.set(xlim=(1.999,limit),ylim=(0,float(max(amps**2))*1.08 if limit>2.1 else .031),
               xlabel='Parameter b',ylabel='Squared amplitude A²')
        ax.grid(alpha=.18)
    axes[0].set_title('Full simulated range')
    axes[1].set_title('Near the threshold')
    axes[0].legend(fontsize=8)
    fig.suptitle('Amplitude scaling: A² becomes linear near b = 2')
    save(fig,'04_amplitude_scaling')
    fig,ax=plt.subplots(figsize=(7,4.8),layout='constrained')
    ax.plot(bs,periods,'o-',color=blue,ms=4,label='Measured period')
    ax.axhline(2*np.pi,color=orange,ls='--',label='Threshold prediction: 2π')
    ax.set(xlabel='Parameter b',ylabel='Period (scaled time)',
           title='Period approaches 2π as b approaches 2 from above')
    ax.legend(); ax.grid(alpha=.18)
    save(fig,'05_period')
    with PdfPages(OUT/'simulation_figures.pdf') as pdf:
        for fig,name in figs:
            pdf.savefig(fig,bbox_inches='tight')
    # Compact preview of all five figures for review and conversation.
    from matplotlib.image import imread
    fig,axes=plt.subplots(3,2,figsize=(14,15),layout='constrained')
    for ax,(source,name) in zip(axes.flat,figs):
        ax.imshow(imread(FIG/f'{name}.png')); ax.axis('off')
    axes.flat[-1].axis('off')
    axes.flat[-1].text(.05,.85,'BRUSSELATOR | NUMERICAL VERIFICATION\n\na = 1; predicted threshold b = 2\n\nNear-threshold fits and validation:\nsee results/summary.json\n\nAll data generated from the nonlinear ODEs.\nThese figures are not the finished poster.',
                      fontsize=15,va='top',linespacing=1.7)
    fig.savefig(FIG/'overview.png',dpi=130,bbox_inches='tight')


if __name__=='__main__':
    main()
