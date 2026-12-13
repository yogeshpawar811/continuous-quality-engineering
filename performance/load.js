import http from 'k6/http';
import {check} from 'k6';
export const options={vus:4,duration:'5s',thresholds:{http_req_failed:['rate<=0.01'],http_req_duration:['p(95)<=500'],checks:['rate==1']}};
export default function(){const r=http.get('http://127.0.0.1:8000/health');check(r,{'status 200':x=>x.status===200});}
