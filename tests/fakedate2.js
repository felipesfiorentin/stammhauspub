const R=Date,F=new R(process.env.FAKE_AT).getTime(),off=F-R.now();
class D extends R{constructor(...a){if(a.length===0)super(R.now()+off);else super(...a)}static now(){return R.now()+off}}
global.Date=D;
