/* Four-node RK4. Rows of k are total, ordinary and signed excess. */
static void rates(const double *z, const double *m, const double *u,
                  const double *q, double *k, double *incoming) {
    double pos[4], neg[4];
    for (int i=0;i<4;i++) {
        pos[i]=z[i]>0 ? z[i] : 0;
        neg[i]=z[i]<0 ? -z[i] : 0;
        k[8+i]=0;
        if (incoming) incoming[i]=0;
    }
    for (int i=0;i<4;i++) for (int j=0;j<4;j++) {
        double c=q[4*i+j];
        if (!c) continue;
        double p=pos[i]>pos[j] ? c*(pos[i]-pos[j]) : 0;
        double n=neg[i]>neg[j] ? c*(neg[i]-neg[j]) : 0;
        if (incoming) incoming[j]+=p;
        k[8+i]-=p-n;
        k[8+j]+=p-n;
    }
    for (int i=0;i<4;i++) {
        const double *r=m+4*i;
        k[4+i]=r[0]*z[0]+r[1]*z[1]+r[2]*z[2]+r[3]*z[3]+u[i];
        k[i]=k[4+i]+k[8+i];
    }
}

__declspec(dllexport) void ring(double *y, const double *m, const double *u,
                                const double *q, double h) {
    double a[12],b[12],c[12],d[12],z[4];
    for (int t=0;t<256;t++) {
        rates(y,m,u,q,a,0);
        for (int i=0;i<4;i++) z[i]=y[i]+h/2*a[i];
        rates(z,m,u,q,b,0);
        for (int i=0;i<4;i++) z[i]=y[i]+h/2*b[i];
        rates(z,m,u,q,c,0);
        for (int i=0;i<4;i++) z[i]=y[i]+h*c[i];
        rates(z,m,u,q,d,0);
        for (int i=0;i<12;i++) y[i]+=(h/6)*(a[i]+2*b[i]+2*c[i]+d[i]);
    }
    rates(y,m,u,q,a,y+12);
    for (int i=0;i<4;i++) y[16+i]=a[8+i];
}
