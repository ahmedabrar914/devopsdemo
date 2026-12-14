import http from 'k6/http';
import { check, sleep } from 'k6';
export const options = {
  stages: [{duration:'30s',target:10},{duration:'1m',target:10},{duration:'30s',target:0}],
  thresholds: {http_req_failed:['rate<0.01'],http_req_duration:['p(95)<300'],checks:['rate>0.99']}
};
export default function () {
  const base = __ENV.BASE_URL || 'http://localhost:8080';
  const key = 'load-' + __VU + '-' + __ITER + '-' + Date.now();
  const body = JSON.stringify({sku:'demo',quantity:1});
  const params = {headers:{'Content-Type':'application/json','Idempotency-Key':key}};
  const first = http.post(base+'/orders',body,params);
  check(first,{'created':r=>r.status===201});
  const retry = http.post(base+'/orders',body,params);
  check(retry,{'retry accepted':r=>r.status===200,'same order':r=>r.body===first.body});
  sleep(1);
}
