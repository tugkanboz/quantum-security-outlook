'use strict';
const profiles = {
  'RSA-2048 key transport':'Replace key transport with protocol-supported ML-KEM or hybrid establishment.',
  'ECDHE / X25519':'Pilot X25519MLKEM768 and record negotiated groups on each hop.',
  'ECDSA / Ed25519':'Pilot ML-DSA verification and a signed trust-root transition.',
  'RSA-PSS':'Plan verifier upgrades and retirement of old signing keys.',
  'AES-256-GCM':'Inspect key wrapping, nonce allocation and backups.',
  'Hybrid X25519MLKEM768':'Verify actual negotiation, fallback policy and certificate signatures.'
};
const sectors = {
  Banking:'Include settlement partners and hardware security modules.',
  Healthcare:'Include exports, imaging archives and research copies.',
  Government:'Include offline archives and interagency links.',
  Telecom:'Check roaming partners, gateways and older clients.',
  Blockchain:'Review wallet recovery and consensus rules.',
  Industrial:'Test root rotation on the oldest supported device.',
  Software:'Include build provenance and offline update verification.'
};
function plan(algorithm,life,migration,year,delay=0) {
  if(!Object.hasOwn(profiles,algorithm)||![life,migration,year,delay].every(Number.isInteger)||
     life<0||life>80||migration<0||migration>40||year<2026||year>2100||delay<0||delay>30)
    throw RangeError('Check the whole-year inputs and limits.');
  const signing=/ECDSA|RSA-PSS/.test(algorithm);
  const review=/AES|Hybrid/.test(algorithm);
  const finish=2026+delay+migration;
  const horizon=signing?finish:finish+life;
  const margin=year-horizon;
  return {finish,horizon,margin,signing,review,
    status:review?'Review dependencies':margin<=0?'Start now':margin<=2?'Plan this cycle':'Schedule and monitor'};
}
if(typeof module!=='undefined') module.exports={plan,profiles,sectors};
