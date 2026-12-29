(()=>{var Q,w,Te,vn,N,ke,Se,Pe,re,X,R,Fe,le,ae,se,bn,$={},J=[],yn=/acit|ex(?:s|g|n|p|$)|rph|grid|ows|mnc|ntw|ine[ch]|zoo|^ord|itera/i,ee=Array.isArray;function z(t,e){for(var i in e)t[i]=e[i];return t}function ce(t){t&&t.parentNode&&t.parentNode.removeChild(t)}function xn(t,e,i){var o,r,s,a={};for(s in e)s=="key"?o=e[s]:s=="ref"?r=e[s]:a[s]=e[s];if(arguments.length>2&&(a.children=arguments.length>3?Q.call(arguments,2):i),typeof t=="function"&&t.defaultProps!=null)for(s in t.defaultProps)a[s]===void 0&&(a[s]=t.defaultProps[s]);return Y(t,a,o,r,null)}function Y(t,e,i,o,r){var s={type:t,props:e,key:i,ref:o,__k:null,__:null,__b:0,__e:null,__c:null,constructor:void 0,__v:r??++Te,__i:-1,__u:0};return r==null&&w.vnode!=null&&w.vnode(s),s}function F(t){return t.children}function G(t,e){this.props=t,this.context=e}function j(t,e){if(e==null)return t.__?j(t.__,t.__i+1):null;for(var i;e<t.__k.length;e++)if((i=t.__k[e])!=null&&i.__e!=null)return i.__e;return typeof t.type=="function"?j(t):null}function wn(t){if(t.__P&&t.__d){var e=t.__v,i=e.__e,o=[],r=[],s=z({},e);s.__v=e.__v+1,w.vnode&&w.vnode(s),de(t.__P,s,e,t.__n,t.__P.namespaceURI,32&e.__u?[i]:null,o,i??j(e),!!(32&e.__u),r),s.__v=e.__v,s.__.__k[s.__i]=s,Ne(o,s,r),e.__e=e.__=null,s.__e!=i&&Ie(s)}}function Ie(t){if((t=t.__)!=null&&t.__c!=null)return t.__e=t.__c.base=null,t.__k.some(function(e){if(e!=null&&e.__e!=null)return t.__e=t.__c.base=e.__e}),Ie(t)}function Ce(t){(!t.__d&&(t.__d=!0)&&N.push(t)&&!Z.__r++||ke!=w.debounceRendering)&&((ke=w.debounceRendering)||Se)(Z)}function Z(){try{for(var t,e=1;N.length;)N.length>e&&N.sort(Pe),t=N.shift(),e=N.length,wn(t)}finally{N.length=Z.__r=0}}function qe(t,e,i,o,r,s,a,c,m,d,u){var f,l,p,h,x,b,g=o&&o.__k||J,v=e.length;for(m=kn(i,e,g,m,v),f=0;f<v;f++)(p=i.__k[f])!=null&&(l=p.__i!=-1&&g[p.__i]||$,p.__i=f,b=de(t,p,l,r,s,a,c,m,d,u),h=p.__e,p.ref&&l.ref!=p.ref&&(l.ref&&pe(l.ref,null,p),u.push(p.ref,p.__c||h,p)),x==null&&h!=null&&(x=h),4&p.__u?(m=ze(p,m,t),l.__e&&(l.__e=null)):typeof p.type=="function"&&b!==void 0?m=b:h&&(m=h.nextSibling),p.__u&=-7);return i.__e=x,m}function kn(t,e,i,o,r){var s,a,c,m,d,u=i.length,f=u,l=0;for(t.__k=new Array(r),s=0;s<r;s++)(a=e[s])!=null&&typeof a!="boolean"&&typeof a!="function"?(typeof a=="string"||typeof a=="number"||typeof a=="bigint"||a.constructor==String?a=t.__k[s]=Y(null,a,null,null,null):ee(a)?a=t.__k[s]=Y(F,{children:a},null,null,null):a.constructor===void 0&&a.__b>0?a=t.__k[s]=Y(a.type,a.props,a.key,a.ref?a.ref:null,a.__v):t.__k[s]=a,m=s+l,a.__=t,a.__b=t.__b+1,c=null,(d=a.__i=Cn(a,i,m,f))!=-1&&(f--,(c=i[d])&&(c.__u|=2)),c==null||c.__v==null?(d==-1&&(r>u?l--:r<u&&l++),typeof a.type!="function"&&(a.__u|=4)):d!=m&&(d==m-1?l--:d==m+1?l++:(d>m?l--:l++,a.__u|=4))):t.__k[s]=null;if(f)for(s=0;s<u;s++)(c=i[s])!=null&&(2&c.__u)==0&&(c.__e==o&&(o=j(c)),Ee(c,c));return o}function ze(t,e,i){var o,r;if(typeof t.type=="function"){for(o=t.__k,r=0;o&&r<o.length;r++)o[r]&&(o[r].__=t,e=ze(o[r],e,i));return e}t.__e!=e&&(e&&t.type&&!e.parentNode&&(e=j(t)),e=i.insertBefore(t.__e,e||null));do e=e&&e.nextSibling;while(e!=null&&e.nodeType==8);return e}function Cn(t,e,i,o){var r,s,a,c=t.key,m=t.type,d=e[i],u=d!=null&&(2&d.__u)==0;if(d===null&&c==null||u&&c==d.key&&m==d.type)return i;if(o>(u?1:0)){for(r=i-1,s=i+1;r>=0||s<e.length;)if((d=e[a=r>=0?r--:s++])!=null&&(2&d.__u)==0&&c==d.key&&m==d.type)return a}return-1}function Ue(t,e,i){e[0]=="-"?t.setProperty(e,i??""):t[e]=i==null?"":typeof i!="number"||yn.test(e)?i:i+"px"}function W(t,e,i,o,r){var s,a;e:if(e=="style")if(typeof i=="string")t.style.cssText=i;else{if(typeof o=="string"&&(t.style.cssText=o=""),o)for(e in o)i&&e in i||Ue(t.style,e,"");if(i)for(e in i)o&&i[e]==o[e]||Ue(t.style,e,i[e])}else if(e[0]=="o"&&e[1]=="n")s=e!=(e=e.replace(Fe,"$1")),a=e.toLowerCase(),e=a in t||e=="onFocusOut"||e=="onFocusIn"?a.slice(2):e.slice(2),t.l||(t.l={}),t.l[e+s]=i,i?o?i[R]=o[R]:(i[R]=le,t.addEventListener(e,s?se:ae,s)):t.removeEventListener(e,s?se:ae,s);else{if(r=="http://www.w3.org/2000/svg")e=e.replace(/xlink(H|:h)/,"h").replace(/sName$/,"s");else if(e!="width"&&e!="height"&&e!="href"&&e!="list"&&e!="form"&&e!="tabIndex"&&e!="download"&&e!="rowSpan"&&e!="colSpan"&&e!="role"&&e!="popover"&&e in t)try{t[e]=i??"";break e}catch{}typeof i=="function"||(i==null||i===!1&&e[4]!="-"?t.removeAttribute(e):t.setAttribute(e,e=="popover"&&i==1?"":i))}}function Ae(t){return function(e){if(this.l){var i=this.l[e.type+t];if(e[X]==null)e[X]=le++;else if(e[X]<i[R])return;return i(w.event?w.event(e):e)}}}function de(t,e,i,o,r,s,a,c,m,d){var u,f,l,p,h,x,b,g,v,U,S,P,A,E,B,_,y=e.type;if(e.constructor!==void 0)return null;128&i.__u&&(m=!!(32&i.__u),s=[c=e.__e=i.__e]),(u=w.__b)&&u(e);e:if(typeof y=="function"){f=a.length;try{if(v=e.props,U=y.prototype&&y.prototype.render,S=(u=y.contextType)&&o[u.__c],P=u?S?S.props.value:u.__:o,i.__c?g=(l=e.__c=i.__c).__=l.__E:(U?e.__c=l=new y(v,P):(e.__c=l=new G(v,P),l.constructor=y,l.render=An),S&&S.sub(l),l.state||(l.state={}),l.__n=o,p=l.__d=!0,l.__h=[],l._sb=[]),U&&l.__s==null&&(l.__s=l.state),U&&y.getDerivedStateFromProps!=null&&(l.__s==l.state&&(l.__s=z({},l.__s)),z(l.__s,y.getDerivedStateFromProps(v,l.__s))),h=l.props,x=l.state,l.__v=e,p)U&&y.getDerivedStateFromProps==null&&l.componentWillMount!=null&&l.componentWillMount(),U&&l.componentDidMount!=null&&l.__h.push(l.componentDidMount);else{if(U&&y.getDerivedStateFromProps==null&&v!==h&&l.componentWillReceiveProps!=null&&l.componentWillReceiveProps(v,P),e.__v==i.__v||!l.__e&&l.shouldComponentUpdate!=null&&l.shouldComponentUpdate(v,l.__s,P)===!1){e.__v!=i.__v&&(l.props=v,l.state=l.__s,l.__d=!1),e.__e=i.__e,e.__k=i.__k,e.__k.some(function(T){T&&(T.__=e)}),J.push.apply(l.__h,l._sb),l._sb=[],l.__h.length&&a.push(l),c=j(i);break e}l.componentWillUpdate!=null&&l.componentWillUpdate(v,l.__s,P),U&&l.componentDidUpdate!=null&&l.__h.push(function(){l.componentDidUpdate(h,x,b)})}if(l.context=P,l.props=v,l.__P=t,l.__e=!1,A=w.__r,E=0,U)l.state=l.__s,l.__d=!1,A&&A(e),u=l.render(l.props,l.state,l.context),J.push.apply(l.__h,l._sb),l._sb=[];else do l.__d=!1,A&&A(e),u=l.render(l.props,l.state,l.context),l.state=l.__s;while(l.__d&&++E<25);l.state=l.__s,l.getChildContext!=null&&(o=z(z({},o),l.getChildContext())),U&&!p&&l.getSnapshotBeforeUpdate!=null&&(b=l.getSnapshotBeforeUpdate(h,x)),B=u!=null&&u.type===F&&u.key==null?je(u.props.children):u,c=qe(t,ee(B)?B:[B],e,i,o,r,s,a,c,m,d),l.base=e.__e,e.__u&=-161,l.__h.length&&a.push(l),g&&(l.__E=l.__=null)}catch(T){if(a.length=f,e.__v=null,m||s!=null){if(T.then){for(e.__u|=m?160:128;c&&c.nodeType==8&&c.nextSibling;)c=c.nextSibling;s!=null&&(s[s.indexOf(c)]=null),e.__e=c}else if(s!=null)for(_=s.length;_--;)ce(s[_])}else e.__e=i.__e;e.__k==null&&(e.__k=i.__k||[]),T.then||Be(e),w.__e(T,e,i)}}else s==null&&e.__v==i.__v?(e.__k=i.__k,e.__e=i.__e):c=e.__e=Un(i.__e,e,i,o,r,s,a,m,d);return(u=w.diffed)&&u(e),128&e.__u?void 0:c}function Be(t){t&&(t.__c&&(t.__c.__e=!0),t.__k&&t.__k.some(Be))}function Ne(t,e,i){for(var o=0;o<i.length;o++)pe(i[o],i[++o],i[++o]);w.__c&&w.__c(e,t),t.some(function(r){try{t=r.__h,r.__h=[],t.some(function(s){s.call(r)})}catch(s){w.__e(s,r.__v)}})}function je(t){return typeof t!="object"||t==null||t.__b>0?t:ee(t)?t.map(je):t.constructor!==void 0?null:z({},t)}function Un(t,e,i,o,r,s,a,c,m){var d,u,f,l,p,h,x,b=i.props||$,g=e.props,v=e.type;if(v=="svg"?r="http://www.w3.org/2000/svg":v=="math"?r="http://www.w3.org/1998/Math/MathML":r||(r="http://www.w3.org/1999/xhtml"),s!=null){for(d=0;d<s.length;d++)if((p=s[d])&&"setAttribute"in p==!!v&&(v?p.localName==v:p.nodeType==3)){t=p,s[d]=null;break}}if(t==null){if(v==null)return document.createTextNode(g);t=document.createElementNS(r,v,g.is&&g),c&&(w.__m&&w.__m(e,s),c=!1),s=null}if(v==null)b===g||c&&t.data==g||(t.data=g);else{if(s=v=="textarea"&&g.defaultValue!=null?null:s&&Q.call(t.childNodes),!c&&s!=null)for(b={},d=0;d<t.attributes.length;d++)b[(p=t.attributes[d]).name]=p.value;for(d in b)p=b[d],d=="dangerouslySetInnerHTML"?f=p:d=="children"||d in g||d=="value"&&"defaultValue"in g||d=="checked"&&"defaultChecked"in g||W(t,d,null,p,r);for(d in g)p=g[d],d=="children"?l=p:d=="dangerouslySetInnerHTML"?u=p:d=="value"?h=p:d=="checked"?x=p:c&&typeof p!="function"||b[d]===p||W(t,d,p,b[d],r);if(u)c||f&&(u.__html==f.__html||u.__html==t.innerHTML)||(t.innerHTML=u.__html),e.__k=[];else if(f&&(t.innerHTML=""),qe(e.type=="template"?t.content:t,ee(l)?l:[l],e,i,o,v=="foreignObject"?"http://www.w3.org/1999/xhtml":r,s,a,s?s[0]:i.__k&&j(i,0),c,m),s!=null)for(d=s.length;d--;)ce(s[d]);c&&v!="textarea"||(d="value",v=="progress"&&h==null?t.removeAttribute("value"):h!=null&&(h!==t[d]||v=="progress"&&!h||v=="option"&&h!=b[d])&&W(t,d,h,b[d],r),d="checked",x!=null&&x!=t[d]&&W(t,d,x,b[d],r))}return t}function pe(t,e,i){try{if(typeof t=="function"){var o=typeof t.__u=="function";o&&t.__u(),o&&e==null||(t.__u=t(e))}else t.current=e}catch(r){w.__e(r,i)}}function Ee(t,e,i){var o,r;if(w.unmount&&w.unmount(t),(o=t.ref)&&(o.current&&o.current!=t.__e||pe(o,null,e)),(o=t.__c)!=null){if(o.componentWillUnmount)try{o.componentWillUnmount()}catch(s){w.__e(s,e)}o.base=o.__P=o.__n=null}if(o=t.__k)for(r=0;r<o.length;r++)o[r]&&Ee(o[r],e,i||typeof t.type!="function");i||ce(t.__e),t.__c=t.__=t.__e=void 0}function An(t,e,i){return this.constructor(t,i)}function Le(t,e,i){var o,r,s,a;e==document&&(e=document.documentElement),w.__&&w.__(t,e),r=(o=typeof i=="function")?null:i&&i.__k||e.__k,s=[],a=[],de(e,t=(!o&&i||e).__k=xn(F,null,[t]),r||$,$,e.namespaceURI,!o&&i?[i]:r?null:e.firstChild?Q.call(e.childNodes):null,s,!o&&i?i:r?r.__e:e.firstChild,o,a),Ne(s,t,a),t.props.children=null}Q=J.slice,w={__e:function(t,e,i,o){for(var r,s,a;e=e.__;)if((r=e.__c)&&!r.__)try{if((s=r.constructor)&&s.getDerivedStateFromError!=null&&(r.setState(s.getDerivedStateFromError(t)),a=r.__d),r.componentDidCatch!=null&&(r.componentDidCatch(t,o||{}),a=r.__d),a)return r.__E=r}catch(c){t=c}throw t}},Te=0,vn=function(t){return t!=null&&t.constructor===void 0},G.prototype.setState=function(t,e){var i;i=this.__s!=null&&this.__s!=this.state?this.__s:this.__s=z({},this.state),typeof t=="function"&&(t=t(z({},i),this.props)),t&&z(i,t),t!=null&&this.__v&&(e&&this._sb.push(e),Ce(this))},G.prototype.forceUpdate=function(t){this.__v&&(this.__e=!0,t&&this.__h.push(t),Ce(this))},G.prototype.render=F,N=[],Se=typeof Promise=="function"?Promise.prototype.then.bind(Promise.resolve()):setTimeout,Pe=function(t,e){return t.__v.__b-e.__v.__b},Z.__r=0,re=Math.random().toString(8),X="__d"+re,R="__a"+re,Fe=/(PointerCapture)$|Capture$/i,le=0,ae=Ae(!1),se=Ae(!0),bn=0;var D,k,ue,De,te=0,Xe=[],C=w,Me=C.__b,He=C.__r,Oe=C.diffed,Re=C.__c,Ve=C.unmount,Ke=C.__;function ie(t,e){C.__h&&C.__h(k,t,te||e),te=0;var i=k.__H||(k.__H={__:[],__h:[]});return t>=i.__.length&&i.__.push({}),i.__[t]}function I(t){return te=1,Tn(Ye,t)}function Tn(t,e,i){var o=ie(D++,2);if(o.t=t,!o.__c&&(o.__=[i?i(e):Ye(void 0,e),function(c){var m=o.__N?o.__N[0]:o.__[0],d=o.t(m,c);m!==d&&(o.__N=[d,o.__[1]],o.__c.setState({}))}],o.__c=k,!k.__f)){var r=function(c,m,d){if(!o.__c.__H)return!0;var u=!1,f=o.__c.props!==c;if(o.__c.__H.__.some(function(p){if(p.__N){u=!0;var h=p.__[0];p.__=p.__N,p.__N=void 0,h!==p.__[0]&&(f=!0)}}),s){var l=s.call(this,c,m,d);return u?l||f:l}return!u||f};k.__f=!0;var s=k.shouldComponentUpdate,a=k.componentWillUpdate;k.componentWillUpdate=function(c,m,d){if(this.__e){var u=s;s=void 0,r(c,m,d),s=u}a&&a.call(this,c,m,d)},k.shouldComponentUpdate=r}return o.__N||o.__}function oe(t,e){var i=ie(D++,3);!C.__s&&fe(i.__H,e)&&(i.__=t,i.u=e,k.__H.__h.push(i))}function he(t,e){var i=ie(D++,4);!C.__s&&fe(i.__H,e)&&(i.__=t,i.u=e,k.__h.push(i))}function V(t){return te=5,Sn(function(){return{current:t}},[])}function Sn(t,e){var i=ie(D++,7);return fe(i.__H,e)&&(i.__=t(),i.__H=e,i.__h=t),i.__}function Pn(){for(var t;t=Xe.shift();){var e=t.__H;if(t.__P&&e)try{e.__h.some(ne),e.__h.some(me),e.__h=[]}catch(i){e.__h=[],C.__e(i,t.__v)}}}C.__b=function(t){k=null,Me&&Me(t)},C.__=function(t,e){t&&e.__k&&e.__k.__m&&(t.__m=e.__k.__m),Ke&&Ke(t,e)},C.__r=function(t){He&&He(t),D=0;var e=(k=t.__c).__H;e&&(ue===k?(e.__h=[],k.__h=[],e.__.some(function(i){i.__N&&(i.__=i.__N),i.u=i.__N=void 0})):(e.__h.some(ne),e.__h.some(me),e.__h=[],D=0)),ue=k},C.diffed=function(t){Oe&&Oe(t);var e=t.__c;e&&e.__H&&(e.__H.__h.length&&(Xe.push(e)!==1&&De===C.requestAnimationFrame||((De=C.requestAnimationFrame)||Fn)(Pn)),e.__H.__.some(function(i){i.u&&(i.__H=i.u,i.u=void 0)})),ue=k=null},C.__c=function(t,e){e.some(function(i){try{i.__h.some(ne),i.__h=i.__h.filter(function(o){return!o.__||me(o)})}catch(o){e.some(function(r){r.__h&&(r.__h=[])}),e=[],C.__e(o,i.__v)}}),Re&&Re(t,e)},C.unmount=function(t){Ve&&Ve(t);var e,i=t.__c;i&&i.__H&&(i.__H.__.some(function(o){try{ne(o)}catch(r){e=r}}),i.__H=void 0,e&&C.__e(e,i.__v))};var We=typeof requestAnimationFrame=="function";function Fn(t){var e,i=function(){clearTimeout(o),We&&cancelAnimationFrame(e),setTimeout(t)},o=setTimeout(i,35);We&&(e=requestAnimationFrame(i))}function ne(t){var e=k,i=t.__c;typeof i=="function"&&(t.__c=void 0,i()),k=e}function me(t){var e=k;t.__c=t.__(),k=e}function fe(t,e){return!t||t.length!==e.length||e.some(function(i,o){return i!==t[o]})}function Ye(t,e){return typeof e=="function"?e(t):e}var In=0;function n(t,e,i,o,r,s){e||(e={});var a,c,m=e;if("ref"in m)for(c in m={},e)c=="ref"?a=e[c]:m[c]=e[c];var d={type:t,props:m,key:i,ref:a,__k:null,__:null,__b:0,__e:null,__c:null,constructor:void 0,__v:--In,__i:-1,__u:0,__source:r,__self:s};if(typeof t=="function"&&(a=t.defaultProps))for(c in a)m[c]===void 0&&(m[c]=a[c]);return w.vnode&&w.vnode(d),d}function Ge(){return n("style",{children:`@font-face {
  font-family: 'EB Garamond';
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url('/fonts/eb-garamond-latin-600-normal.woff2') format('woff2');
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}

@font-face {
  font-family: 'EB Garamond';
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url('/fonts/eb-garamond-vietnamese-600-normal.woff2') format('woff2');
  unicode-range: U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-latin-400-normal.woff2') format('woff2');
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-vietnamese-400-normal.woff2') format('woff2');
  unicode-range: U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-latin-700-normal.woff2') format('woff2');
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-vietnamese-700-normal.woff2') format('woff2');
  unicode-range: U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB;
}
:root {
  color-scheme: light;
  --paper: #f6f6f7;
  --surface: #fff;
  --ink: #19191f;
  --muted: #53535e;
  --primary: #c1122d;
  --soft: #fff1f3;
  --edge: #dfdfe4;
  --control: #9696a0;
  --amber: #8a440a;
  --amber-soft: #fff5e5;
  --red: #982a30;
  --red-soft: #fff0ef;
  --green-light: #08784b;
  --nav-text: #41414b;
  --font: "Be Vietnam Pro", "Segoe UI", system-ui, sans-serif;

  --mono: ui-monospace, Consolas, monospace;
  --ease-out: cubic-bezier(.23, 1, .32, 1);
}

* { box-sizing: border-box; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 1rem/1.55 var(--font); }
h1, h2, h3, p, dl, dd { margin: 0; }
h1, h2 { font-family: var(--font); font-weight: 700; line-height: 1.1; }
h1 { font-size: clamp(2rem, 3vw, 2.75rem); letter-spacing: -.045em; text-wrap: balance; }
h2 { font-size: clamp(1.3rem, 2vw, 1.55rem); letter-spacing: -.025em; }
h3 { font-size: 1.08rem; line-height: 1.35; }
a { color: var(--primary); }
button, input, select, textarea { font: inherit; }
button, summary, input[type="radio"], input[type="checkbox"], input[type="file"], select { cursor: pointer; }
:focus-visible { outline: 3px solid var(--primary); outline-offset: 3px; }
[tabindex="-1"]:focus { outline: none; }
code, pre { font-family: var(--mono); }
pre { margin: 0; white-space: pre-wrap; overflow-wrap: anywhere; font-size: .875rem; }
.shell { width: min(100% - 48px, 1160px); margin-inline: auto; }
.skip { position: fixed; z-index: 2; top: 12px; left: 12px; background: var(--surface); padding: 10px 16px; transform: translateY(-160%); }
.skip:focus { transform: none; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.topbar { background: var(--surface); color: var(--nav-text); border-bottom: 1px solid var(--edge); }
.brand-mark { width: 31px; height: 32px; background: var(--primary); clip-path: polygon(24% 0, 57% 0, 36% 67%, 100% 67%, 89% 100%, 0 100%); }
.topbar-inner { min-height: 68px; display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-block: 8px; }
.brand { display: inline-flex; align-items: center; gap: 11px; min-height: 44px; color: var(--ink); text-decoration: none; font-size: 1.45rem; font-weight: 750; }
.brand:focus-visible { outline-color: var(--primary); }
.connection { display: flex; align-items: center; gap: 8px; font-size: .875rem; }
.connection::before { content: ""; inline-size: 8px; block-size: 8px; flex: 0 0 8px; border-radius: 50%; background: var(--nav-text); }
.connection[data-state="online"]::before { background: var(--green-light); }

main { padding-block: clamp(24px, 4vw, 48px) 52px; }
.page-heading p { margin-top: 10px; color: var(--muted); }
.page-heading { margin-bottom: 28px; }
.workspace { display: grid; grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr); gap: 28px; align-items: start; }
.work, .work > section, .field-grid > div { min-width: 0; }
.panel { background: var(--surface); border: 1px solid var(--edge); border-radius: 12px; }
.panel-body, .panel-footer { padding: clamp(16px, 3vw, 28px); }
.panel-body > * + * { margin-top: 18px; }
.panel-footer { display: flex; justify-content: space-between; align-items: end; gap: 16px; background: var(--paper); border-top: 1px solid var(--edge); border-radius: 0 0 11px 11px; }
fieldset { border: 0; padding: 0; margin-inline: 0; min-inline-size: 0; }
.source-picker { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.source-picker label { position: relative; display: grid; cursor: pointer; }
.source-picker input { position: absolute; opacity: 0; inset: 0; margin: 0; width: 100%; height: 100%; }
.source-picker span { display: grid; place-items: center; min-height: 44px; padding: 5px 8px; border: 1px solid var(--control); border-radius: 7px; text-align: center; }
.source-picker input:checked + span { background: var(--soft); border-color: var(--primary); color: var(--primary); font-weight: 700; box-shadow: inset 0 0 0 1px var(--primary); }
.source-picker input:focus-visible + span { outline: 3px solid var(--primary); outline-offset: 3px; }
label:not(.source-picker label), legend { display: block; font-weight: 700; }
input:not([type="radio"], [type="checkbox"]), select, textarea { width: 100%; min-height: 44px; padding: 8px 11px; border: 1px solid var(--control); border-radius: 7px; background: var(--surface); color: var(--ink); }
label + :is(input, select, textarea) { margin-top: 5px; }
textarea { resize: vertical; font-family: var(--mono); font-size: .9rem; }
.hint, small { color: var(--muted); font-size: .875rem; font-weight: 400; }
.hint { margin-top: 6px; overflow-wrap: anywhere; }
.business { border-top: 1px solid var(--edge); }
.business > summary { padding-block: 10px 0; }
.business small { margin-inline-start: 6px; }
.field-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
details form button { margin-top: 12px; }
button, .download { display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 44px; border: 1px solid var(--control); border-radius: 7px; padding: 8px 15px; background: var(--surface); color: var(--ink); font-weight: 700; text-decoration: none; text-align: center; }
.primary { border-color: var(--primary); background: var(--primary); color: var(--surface); }
button:disabled { opacity: .68; cursor: not-allowed; }
.scope dl { margin-block: 10px 18px; }
.scope dl > div { padding: 13px 0; border-bottom: 1px solid var(--edge); }
.scope dt { font-weight: 700; }
.scope dt code { display: inline-block; margin-inline-end: 6px; color: var(--primary); font-size: .82rem; }
.scope dd, .scope > p { color: var(--muted); font-size: .92rem; }
.scope dd { margin-top: 3px; }
.scope > p { padding: 12px 13px; border-inline-start: 3px solid var(--amber); background: var(--amber-soft); text-wrap: pretty; }
.message { padding: 12px 14px; background: var(--amber-soft); color: var(--amber); border-radius: 6px; overflow-wrap: anywhere; }
.error { background: var(--red-soft); color: var(--red); margin-bottom: 12px; }
.metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; border-block: 1px solid var(--edge); padding-block: 12px; }
.metrics dd { font-size: 1.55rem; color: var(--primary); font-weight: 700; }
.metrics dt { font-size: .88rem; color: var(--muted); }
.coverage { padding: 12px 0; overflow-wrap: anywhere; }
.coverage dl { margin: 8px 0; }
.coverage dl > div { border-top: 1px solid var(--edge); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 18px; padding: 7px 0; }
.coverage dt { font-weight: 600; }
.coverage dd { margin: 0; color: var(--muted); }
.code-view details { margin-top: 16px; color: inherit; }
.code-view details summary { color: inherit; }
.code-view details div { margin-top: 14px; overflow-wrap: anywhere; }
.code-view details div pre { margin-top: 4px; }
details { border-block-start: 1px solid var(--edge); }
summary { min-height: 44px; padding-block: 10px; font-weight: 700; overflow-wrap: anywhere; }
details > :last-child:not(summary) { margin-bottom: 12px; }
.data-list { padding-inline-start: 21px; overflow-wrap: anywhere; }
.snippet, .draft-text { padding: 14px; background: var(--soft); border-radius: 7px; }
.finding { border-top: 1px solid var(--edge); padding-top: 15px; overflow-wrap: anywhere; }
.finding > * + * { margin-top: 10px; }
.finding-status { display: inline-block; padding: 3px 8px; border-radius: 4px; background: var(--soft); color: var(--primary); font-weight: 700; font-size: .86rem; }
.finding-status[data-tone="warning"] { color: var(--amber); background: var(--amber-soft); }
.finding-status[data-tone="alert"] { color: var(--red); background: var(--red-soft); }
.actions { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
@keyframes enter { from { opacity: .25; transform: translateY(12px); } }
@media (hover: hover) and (pointer: fine) {
  button:not(:disabled):hover, .download:hover { box-shadow: inset 0 0 0 1px currentColor; }
}
@media (prefers-reduced-motion: no-preference) {
  button, .download { transition: transform 120ms var(--ease-out); }
  button:not(:disabled):active, .download:active { transform: scale(.98); }
}
@media (max-width: 910px) {
  .workspace { grid-template-columns: 1fr; }
}
@media (max-width: 470px) {
  .shell { width: calc(100% - 28px); }
  .source-picker, .field-grid { grid-template-columns: 1fr 1fr; }
  .panel-footer { flex-wrap: wrap; align-items: stretch; }
  .panel-footer > div, .panel-footer > .primary { width: 100%; }
}
@media (max-width: 340px) {
  .field-grid { grid-template-columns: 1fr; }
}
.tools { display: flex; gap: 8px; margin-right: auto; margin-left: 30px; }
.tools button { font-size: .9rem; border: none; font-weight: 400; padding-inline: 12px; }
#new-scan { color: var(--primary); font-weight: 700; }
dialog { width: min(92%, 510px); padding: 24px; border: none; border-radius: 14px; color: var(--ink); }
dialog::backdrop { background: #18081580; }
dialog form { float: right; margin-left: 10px; }
dialog h2 { padding-block: 10px; }
#records { display: grid; gap: 10px; margin-top: 18px; }
#records button { overflow-wrap: anywhere; }
.panel-body { overflow-wrap: anywhere; }
.panel-footer { flex-wrap: wrap; }
@media (max-width: 910px) {
  .workspace { gap: 16px; }
  .page-heading { margin-bottom: 18px; }
  .topbar-inner { flex-wrap: wrap; gap: 0; }
  .tools { order: 3; width: 100%; margin: 0; justify-content: space-between; gap: 0; }
  .tools button { padding: 4px; font-size: .8rem; }
  .page-heading p { display: none; }
  .source-picker { grid-template-columns: repeat(2, 1fr); }
  .field-grid { grid-template-columns: 1fr; }
}

.hero, .intro-info, .review-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr);
  gap: clamp(28px, 5vw, 72px);
}
.hero { align-items: center; padding: 4vh 0 8vh; }
.hero { position: relative; isolation: isolate; perspective: 1100px; }
#flow { position: absolute; z-index: -1; pointer-events: none; bottom: 0; width: 100%; height: 145px; }
.scan-strip { display: flex; align-items: center; gap: 14px; margin-top: 15px; min-height: 44px; overflow: hidden; }
#signal { display: flex; flex: 1; min-width: 70px; height: 30px; align-items: center; gap: 2px; }
#signal i { flex: 1; background: var(--primary); border-radius: 2px; transform: scaleY(.32); }
#trace { flex: 0 1 64%; min-width: 0; height: 24px; overflow: hidden; color: var(--muted); }
#trace:empty { display: none; }
#trace code { display: block; line-height: 24px; font-size: .8rem; white-space: nowrap; text-overflow: ellipsis; overflow: hidden; direction: rtl; text-align: left; }
.monitor.scanning #signal i { background: #e00635; }
.primary { position: relative; overflow: hidden; }
.primary::before { content: ""; position: absolute; width: 200%; aspect-ratio: 1; border-radius: 50%; top: var(--press-y); left: var(--press-x); translate: -50% -50%; background: white; opacity: 0; pointer-events: none; }
@media (prefers-reduced-motion: no-preference) {
  .hero { padding-bottom: max(8vh, 105px); }
  .hero em::after {
    content: "";
    position: absolute;
    inset: auto 0 0;
    height: .08em;
    border-radius: 80% 20%;
    background: currentColor;
    animation: underline 680ms 320ms var(--ease-out) both;
    transform-origin: left;
  }
  .sample { box-shadow: 0 22px 45px -26px #56121f45; }
  #signal i { animation: signal 1.65s ease-in-out infinite; }
  .scanning #signal i { animation-duration: 460ms; }
  #preview #signal i { animation: signal .85s ease-in-out 3; }
  #preview .scanning #signal i { animation: signal .46s ease-in-out infinite; }
  #preview .monitor { animation: verify-scan 1.4s ease-out; }
  .timeline li { animation: enter 460ms var(--ease-out) both; }
  .timeline li:nth-child(2) { animation-delay: 90ms; }
  .timeline li:nth-child(3) { animation-delay: 180ms; }
  .timeline li:nth-child(4) { animation-delay: 270ms; }
  .timeline li:nth-child(5) { animation-delay: 360ms; }
  .monitor.scanning .timeline li { animation: none; }
  .finding .finding-status { animation: stamp 550ms 260ms var(--ease-out) both; }
  .finding:nth-child(2) .finding-status { animation-delay: 380ms; }
  .finding:nth-child(3) .finding-status { animation-delay: 500ms; }
  .draft-text { animation: unfold 700ms var(--ease-out) both; }
  @keyframes unfold { from { clip-path: inset(0 0 95%); opacity: .5; } to { clip-path: inset(0); opacity: 1; } }
  @keyframes stamp {
    from { opacity: .1; transform: rotate(-5deg) scale(1.18); }
    55% { transform: rotate(1deg) scale(.95); }
    to { transform: rotate(0) scale(1); }
  }
  @keyframes signal {
    0%, 100% { transform: scaleY(.22); opacity: .4; }
    48% { transform: scaleY(1); opacity: 1; }
  }
  @keyframes verify-scan { from { background: var(--soft); } to { background: transparent; } }
}
@media (hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference) {
  .sample { transition: rotate 300ms var(--ease-out), box-shadow 300ms ease; }
  .sample:hover { rotate: 1 0 0 var(--tilt-x, 0deg); box-shadow: 0 28px 60px -22px #56121f55; }
  .sample .code-view pre { transition: transform 280ms var(--ease-out); transform: perspective(600px) rotateY(var(--tilt-y, 0deg)); }
  .findings .finding { transition: translate 320ms var(--ease-out), box-shadow 320ms ease, border-color 240ms ease; }
  .findings .finding:hover { translate: 0 -5px; box-shadow: 0 16px 32px -18px #37131e45; }
}
@media (prefers-reduced-motion: reduce) {
  #flow, #signal { display: none; }
  .scan-strip:has(#trace:empty) { display: none; }
  #trace { flex: 1; }
}
.hero h1 { font-size: clamp(2.45rem, 4.4vw, 4rem); line-height: 1.16; text-wrap: balance; }
.hero em { color: var(--primary); font-style: normal; }
.hero p, .intro-info p { color: var(--muted); margin-top: 18px; max-width: 48ch; }
.hero .actions { margin-top: 26px; }
.hero button { min-height: 50px; }
.sample { margin: 0; background: white; border-radius: 12px; overflow: hidden; border: 1px solid var(--edge); }
.sample figcaption { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 10px 16px 10px 24px; }
.annotation { padding: 20px 24px; }
#replay { min-width: 44px; padding: 0; border: none; color: var(--primary); font: 1.65rem/1 system-ui; }
.code-view, .code-view pre, .monitor, .outgoing, .finding, .hero em { position: relative; }
.code-view, .outgoing { overflow: hidden; }
.code-view pre { z-index: 1; }
.code-view b { display: inline-block; }
.finding { scroll-margin-top: 16px; }
.finding-top strong { position: relative; }
.finding-top strong::after {
  content: "";
  position: absolute;
  inset: auto 0 0;
  height: 2px;
  background: var(--control);
  transform-origin: left;
}
.finding-top:has([data-tone="alert"]) strong::after { background: var(--primary); }
.finding-top:has([data-tone="warning"]) strong::after { background: var(--amber); }
@media (prefers-reduced-motion: reduce) {
  #replay { display: none; }
}
@media (prefers-reduced-motion: no-preference) {
  .hero h1, .hero > div > p, .hero .actions, .sample, .intro-info {
    animation: enter 480ms var(--ease-out) both;
  }
  .hero > div > p { animation-delay: 80ms; }
  .hero .actions { animation-delay: 150ms; }
  .intro-info { animation-delay: 210ms; }
  .sample { animation-delay: 90ms; }
  .code-view::after, .outgoing::after {
    content: "";
    pointer-events: none;
    position: absolute;
    inset: 0;
    background: linear-gradient(transparent 70%, #ff435829 97%, #ff5269 99%, #ffbdc6);
    animation: sweep 1.2s 260ms cubic-bezier(.65,0,.35,1) both;
  }
  .code-view mark { animation: highlight 450ms 850ms ease-out both; }
  .code-view b { animation: detect 520ms 950ms var(--ease-out) both; }
  .annotation { animation: enter 480ms 1s var(--ease-out) both; }
  .panel.enter { animation: enter 320ms var(--ease-out) both; }
  .outgoing::after { animation-duration: 900ms; animation-delay: 0ms; }
  .metrics dd, .finding { animation: enter 420ms var(--ease-out) both; }
  .metrics div:nth-child(2) dd, .finding:nth-child(2) { animation-delay: 100ms; }
  .metrics div:nth-child(3) dd, .finding:nth-child(3) { animation-delay: 200ms; }
  .finding-top strong::after { animation: underline 480ms 320ms var(--ease-out) both; }
  .finding .location { animation: highlight 850ms 350ms ease-out both; }
  .now .dot { position: relative; }
  .now .dot::after {
    content: "";
    position: absolute;
    inset: -6px;
    border: 2px solid transparent;
    border-top-color: var(--primary);
    border-right-color: var(--primary);
    border-radius: 50%;
    animation: spin 850ms linear infinite;
  }
  .timeline .done:not(:last-child)::after {
    content: "";
    position: absolute;
    top: 36px;
    bottom: 0;
    left: 17px;
    border-left: 2px solid var(--ink);
    transform-origin: top;
    animation: connect 350ms var(--ease-out) both;
  }
  .timeline .done:nth-child(2)::after { animation-delay: 180ms; }
  .timeline .done:has(+ .skipped)::after { display: none; }
  dialog[open] { animation: enter 240ms var(--ease-out); }
  details[open] > :not(summary) { animation: enter 240ms var(--ease-out); }
  .source-field:not([hidden]) { animation: enter 220ms var(--ease-out); }
  .source-picker span { transition: background-color 160ms ease, color 160ms ease, border-color 160ms ease; }
  @keyframes sweep {
    from { transform: translateY(-100%); opacity: 0; }
    20%, 74% { opacity: 1; }
    to { transform: translateY(0); opacity: 0; }
  }
  @keyframes highlight { from { background-color: transparent; } 45% { background-color: #ef354b52; } }
  @keyframes detect { from { transform: scale(.96); } 40% { transform: scale(1.07); color: white; } }
  @keyframes connect { from { transform: scaleY(0); } }
  @keyframes underline { from { transform: scaleX(0); } }
  @keyframes spin { to { transform: rotate(1turn); } }
}
@media (hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference) {
  .primary:hover:not(:disabled) { transform: translateY(-2px); }
  #replay:hover { transform: rotate(-35deg); }
  .finding { transition: border-color 180ms ease; }
  .finding:hover { border-color: var(--control); }
}
.code-view, .outgoing { background: #211b23; color: #faf7f8; padding: 26px; }
.code-view code { font-size: .9rem; color: #edcdd2; }
.code-view pre { margin-top: 22px; line-height: 2; }
.code-view span { color: #c3b4c6; }
.code-view mark { color: white; background: #632439; }
.code-view b { color: #ffc1c6; }
.annotation strong { color: var(--primary); }
.annotation p { margin-top: 6px; font-size: .93rem; }
.intro-info { padding-top: 30px; border-top: 1px solid var(--edge); }
.intro-info dl div { display: flex; gap: 22px; padding-bottom: 18px; }
.intro-info dt { font-weight: 700; color: var(--primary); }
.workspace:not([data-stage="source"]) { display: block; }
.monitor { padding: 24px; }
.timeline { padding: 0; list-style: none; margin: 24px 0 0; }
.timeline li { position: relative; display: grid; grid-template-columns: 36px 1fr; gap: 14px; padding-bottom: 23px; }
.timeline li:not(:last-child)::before { content: ""; position: absolute; left: 17px; top: 36px; bottom: 0; border-left: 1px dashed var(--control); }
.dot { display: grid; place-items: center; width: 36px; height: 36px; border-radius: 50%; border: 1px solid var(--control); font: 700 14px var(--mono); }
.done .dot { background: var(--ink); color: white; border: none; }
.now .dot { background: var(--primary); color: white; border: none; box-shadow: 0 0 0 5px #f7d9df; }
.timeline p, #mode-note, .skipped { color: var(--muted); font-size: .87rem; }
.timeline small { margin-left: 10px; }
.pulse { color: var(--primary); font-weight: 700; }
#mode-note { border-top: 1px solid var(--edge); padding-top: 14px; }
.static-scan .monitor { padding: 0 0 24px; }
.outgoing { border-radius: 10px; align-self: start; overflow-wrap: anywhere; }
.outgoing > * + * { margin-top: 18px; }
.outgoing details { border-color: #6a646f; }
.outgoing summary:focus-visible { outline-color: white; }
.outgoing pre { color: var(--ink); }
.privacy { color: #efd1d8; font-size: .9rem; }
#preview .panel-footer { position: sticky; bottom: 0; align-items: center; padding-block: 14px; }
#preview details, #preview summary { scroll-margin-bottom: 90px; }
#preview-heading, #results-heading { font-size: clamp(1.7rem, 3vw, 2.4rem); }
#results { background: transparent; border: 0; }
#results .panel-body { padding: 0 0 22px; }
.summary, .finding-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.summary strong { font-size: 1.15rem; }
.adjust { padding: 10px 18px; background: white; border: 1px solid var(--edge); border-radius: 8px; }
.adjust details { border: none; }
.adjust .message { padding: 6px; }
.adjust form { display: flex; align-items: end; gap: 14px; flex-wrap: wrap; }
.findings { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 16px; }
.finding { padding: 20px; border-radius: 10px; border: 1px solid var(--edge); background: var(--surface); font-size: .93rem; }
.finding-top strong { font-family: var(--mono); font-size: 1.45rem; }
.finding h3 { font-size: 1.19rem; min-height: 2.7em; }
.finding .location { display: block; font-size: .86rem; padding: 9px; background: var(--paper); }
.finding-status:not([data-tone]) { background: #edf1f2; color: #40495b; }
.finding summary { font-size: .86rem; }
#results .panel-footer { background: white; border-radius: 10px; align-items: center; }
@media (prefers-reduced-motion: no-preference) {
  .pulse { animation: pulse 1.4s var(--ease-out) infinite; }
  .timeline .done .dot { animation: checked 420ms var(--ease-out) both; }
  .timeline .done:nth-child(2) .dot { animation-delay: 180ms; }
  @keyframes checked {
    from { transform: scale(.88); background: var(--primary); }
    55% { transform: scale(1.08); }
    to { transform: scale(1); background: var(--ink); }
  }
  @keyframes pulse { 50% { opacity: .45; } }
}
@media (max-width: 960px) {
  .hero, .intro-info, .review-grid, .findings { grid-template-columns: minmax(0,1fr); }
  .hero { padding: 12px 0 32px; }
  #flow { height: 100px; bottom: -12px; }
  .finding h3 { min-height: 0; }
  .monitor { padding: 12px 4px; }
  .code-view, .outgoing { padding: 16px; }
  .code-view pre { font-size: .8rem; }
  .summary .actions { flex-wrap: wrap; }
  .workspace:has(#source[aria-busy]) .monitor { grid-row: 1; }
}
.stack { display: flex; flex-direction: column; align-items: flex-start; gap: 16px; min-width: 0; }
.stack > :is(div,article,details,section) { width: 100%; }
.stack h1 { font-size: clamp(1.45rem, 2.6vw, 2rem); line-height: 1.28; }
.stack h2, .finding h2 { font-size: 1.15rem; line-height: 1.4; }
.finding { position: relative; display: flex; flex-direction: column; }
.finding .detail-link { margin-top: auto; padding: 18px 0 0; justify-content: space-between; color: var(--primary); border: 0; background: transparent; }
.finding .detail-link::after { content: ""; position: absolute; inset: 0; border-radius: 10px; }
.finding .detail-link:focus-visible::after { outline: 3px solid var(--primary); }
.finding .detail-link:hover { box-shadow: none; }
.finding .detail-link:active { transform: none; }
.finding > :nth-last-child(2) { margin-bottom: 16px; }
button[aria-pressed="true"] { background: var(--primary); color: white; border-color: var(--primary); }
.evidence .review-grid { margin-top: 28px; gap: 36px; }
.evidence .code-view { border-radius: 10px; }
.citation { padding-block: 16px; border-top: 1px solid var(--edge); }
.citation strong { color: var(--primary); }
.citation p { margin-top: 8px; }
.decision, #approval { border-radius: 12px; background: var(--paper); padding: 22px; align-self: start; }
@media(max-width:480px) {
  .decision, #approval { padding: 14px; }
  .evidence .review-grid { gap: 22px; }
}
.guided h1 { margin: 24px 0 8px; font-size: clamp(1.6rem,3vw,2.25rem); }
.guided .hint { margin: 6px 0 12px; }
.guide-section { border-top: 1px solid var(--edge); padding: 26px 0; display:grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.7fr); gap: 32px; overflow-wrap:anywhere; }
.guide-section h2 { font-size:1.18rem; }
.guide-section fieldset { width:100%; margin:0 0 12px; }
.guide-section legend { padding:0; font-weight:700; margin-bottom:6px; }
.answer { display:flex; gap:12px; align-items:center; padding:10px 14px; border:1px solid var(--edge); border-radius:8px; margin-top:6px; min-height:46px; cursor:pointer; }
.answer input { width:18px; height:18px; flex:none; accent-color:var(--primary); }
.answer:has(:checked) { border-color:var(--primary); background:var(--red-soft); }
.progress-line { display:flex; flex-wrap:wrap; align-items:center; gap:16px; margin:24px 0; }
.progress-line progress { flex:1; min-width:70px; accent-color:var(--primary); }
.guided .panel-footer { align-items:center; }
.guided .remedy { background:var(--soft); padding:16px; border-radius:8px; }
.remedy h3 { font-size:1rem; margin-bottom:5px; }
.guided .finding-status[data-tone="neutral"] { color:var(--ink); background:var(--soft); }
@media(max-width:750px) {
 .guide-section { grid-template-columns:minmax(0,1fr); gap:14px; }
}
`})}function $e({hidden:t,start:e,demo:i,canDemo:o}){function r(s){for(let a of s.currentTarget.closest("figure").getAnimations({subtree:!0}))a instanceof CSSAnimation&&!a.effect.target.matches("figure")&&(a.currentTime=0)}return n(F,{children:[n("section",{id:"intro",hidden:t,"aria-labelledby":"intro-heading",children:[n("div",{class:"hero",children:[n("canvas",{id:"flow","aria-hidden":"true"}),n("div",{children:[n("h1",{id:"intro-heading",tabIndex:"-1",children:["D\u1EEF li\u1EC7u c\xE1 nh\xE2n ",n("em",{children:"\u0111i \u0111\xE2u"})," trong \u1EE9ng d\u1EE5ng c\u1EE7a b\u1EA1n?"]}),n("p",{children:"LexFlow \u0111\u1ECDc m\xE3 ngu\u1ED3n, l\u1EA7n theo c\xE1c l\u1EDDi g\u1ECDi API v\xE0 ch\u1EC9 ra d\xF2ng m\xE3 c\u1EA7n r\xE0 so\xE1t c\xF9ng c\u0103n c\u1EE9 ph\xE1p l\xFD li\xEAn quan."}),n("div",{class:"actions",children:[n("button",{id:"start",onClick:e,class:"primary",children:"B\u1EAFt \u0111\u1EA7u r\xE0 so\xE1t \u2192"}),n("button",{id:"example",disabled:!o,onClick:i,children:"Th\u1EED kho m\u1EABu"})]})]}),n("figure",{class:"sample",children:[n("figcaption",{children:["V\xED d\u1EE5 t\u1EEB \u1EE9ng d\u1EE5ng \u0111\u1EB7t s\xE2n c\u1EA7u l\xF4ng",n("button",{id:"replay",onClick:r,type:"button","aria-label":"Ph\xE1t l\u1EA1i hi\u1EC7u \u1EE9ng qu\xE9t m\xE3",title:"Ph\xE1t l\u1EA1i hi\u1EC7u \u1EE9ng qu\xE9t m\xE3",children:"\u21BB"})]}),n("div",{class:"code-view",children:[n("code",{children:"components/DangKyForm.tsx"}),n("pre",{children:[n("span",{children:"09"})," <label>",`
`,n("mark",{children:[n("span",{children:"10"}),' <input type="checkbox"',`
        `,'name="dong_y"'," ",n("b",{children:"defaultChecked"})," />"]}),`
`,n("span",{children:"11"})," </label>"]})]}),n("div",{class:"annotation",children:[n("strong",{children:"C2 \xB7 \xD4 \u0111\u1ED3ng \xFD \u0111\u01B0\u1EE3c t\xEDch s\u1EB5n"}),n("p",{children:"Ki\u1EC3m tra xem ng\u01B0\u1EDDi d\xF9ng c\xF3 ch\u1EE7 \u0111\u1ED9ng l\u1EF1a ch\u1ECDn tr\u01B0\u1EDBc khi \u0111\u0103ng k\xFD hay kh\xF4ng."})]})]})]}),n("div",{class:"intro-info",children:[n("div",{children:[n("h2",{children:"Ba nh\xF3m ki\u1EC3m tra"}),n("p",{children:"R\xE0 so\xE1t \u1EE9ng d\u1EE5ng Next.js v\xE0 Supabase tr\u01B0\u1EDBc khi b\xE0n giao."})]}),n("dl",{children:[n("div",{children:[n("dt",{children:"C1"}),n("dd",{children:"D\u1EEF li\u1EC7u c\xE1 nh\xE2n \u0111\u01B0\u1EE3c g\u1EEDi ra n\u01B0\u1EDBc ngo\xE0i qua d\u1ECBch v\u1EE5 n\xE0o?"})]}),n("div",{children:[n("dt",{children:"C2"}),n("dd",{children:"\u1EE8ng d\u1EE5ng xin v\xE0 l\u01B0u s\u1EF1 \u0111\u1ED3ng \xFD c\u1EE7a ng\u01B0\u1EDDi d\xF9ng ra sao?"})]}),n("div",{children:[n("dt",{children:"C3"}),n("dd",{children:"Lo\u1EA1i h\xECnh, quy m\xF4 v\xE0 d\u1EEF li\u1EC7u nh\u1EA1y c\u1EA3m \u1EA3nh h\u01B0\u1EDFng th\u1EBF n\xE0o \u0111\u1EBFn mi\u1EC5n tr\u1EEB?"})]})]})]})]}),n("dialog",{id:"scope",class:"scope","aria-labelledby":"scope-heading",children:[n("form",{method:"dialog",children:n("button",{children:"\u0110\xF3ng"})}),n("h2",{id:"scope-heading",children:"Ph\u1EA1m vi r\xE0 so\xE1t"}),n("dl",{children:[n("div",{children:[n("dt",{children:[n("code",{children:"C1"})," Chuy\u1EC3n d\u1EEF li\u1EC7u"]}),n("dd",{children:"Lu\u1ED3ng g\u1EEDi d\u1EEF li\u1EC7u c\xE1 nh\xE2n ra n\u01B0\u1EDBc ngo\xE0i."})]}),n("div",{children:[n("dt",{children:[n("code",{children:"C2"})," S\u1EF1 \u0111\u1ED3ng \xFD"]}),n("dd",{children:"C\xE1ch thu th\u1EADp v\xE0 l\u01B0u b\u1EB1ng ch\u1EE9ng \u0111\u1ED3ng \xFD."})]}),n("div",{children:[n("dt",{children:[n("code",{children:"C3"})," \u0110i\u1EC1u ki\u1EC7n mi\u1EC5n tr\u1EEB"]}),n("dd",{children:"Lo\u1EA1i h\xECnh, quy m\xF4 v\xE0 d\u1EEF li\u1EC7u nh\u1EA1y c\u1EA3m."})]})]}),n("p",{children:"K\u1EBFt lu\u1EADn c\u1EA7n \u0111\u01B0\u1EE3c ng\u01B0\u1EDDi c\xF3 chuy\xEAn m\xF4n r\xE0 so\xE1t tr\u01B0\u1EDBc khi s\u1EED d\u1EE5ng."})]})]})}function Je(){"use strict";let t=matchMedia("(prefers-reduced-motion: reduce)"),e=matchMedia("(hover: hover) and (pointer: fine)"),i=document.getElementById("flow"),o=i.getContext("2d"),r=i.parentElement,s=!1,a,c=.5,m=.5;function d(p){let h=i.clientWidth,x=i.clientHeight,b=p/1e3;m+=(c-m)*.06,o.clearRect(0,0,h,x);let g=o.createLinearGradient(0,0,h,0);g.addColorStop(0,"rgba(204, 14, 50, 0)"),g.addColorStop(.35,"rgba(204, 14, 50, .26)"),g.addColorStop(.76,"rgba(222, 26, 57, .55)"),g.addColorStop(1,"rgba(204, 14, 50, 0)"),o.strokeStyle=g,o.lineWidth=1;for(let v=0;v<19;v++){let P=function(A){let E=Math.sin(A*7-S)*.09,B=Math.exp(-((A-m)**2)*25);return x*(.62+E+U*.2-B*(.28+.09*Math.sin(S)))},U=v/18,S=b*.85+U*2.6;o.beginPath();for(let A=0;A<=h;A+=5)o.lineTo(A,P(A/h));if(o.stroke(),v%4===0){let A=(b*.13+U)%1;o.beginPath(),o.arc(h*A,P(A),2.3,0,Math.PI*2),o.fillStyle=g,o.fill()}}a=requestAnimationFrame(d)}function u(){if(cancelAnimationFrame(a),!s||document.hidden||t.matches)return;let p=Math.min(devicePixelRatio,2);i.width=Math.round(i.clientWidth*p),i.height=Math.round(i.clientHeight*p),o.setTransform(p,0,0,p,0,0),a=requestAnimationFrame(d)}new IntersectionObserver(([p])=>{s=p.isIntersecting,u()}).observe(r),new ResizeObserver(u).observe(i),document.addEventListener("visibilitychange",u),t.addEventListener("change",u),r.addEventListener("pointermove",p=>{if(!e.matches||t.matches)return;let h=r.getBoundingClientRect();c=(p.clientX-h.left)/h.width}),r.addEventListener("pointerleave",()=>{c=.5});let f=r.querySelector(".sample");f.addEventListener("pointermove",p=>{if(!e.matches||t.matches)return;let h=f.getBoundingClientRect(),x=(p.clientX-h.left)/h.width-.5,b=(p.clientY-h.top)/h.height-.5;f.style.setProperty("--tilt-x",-b*8+"deg"),f.style.setProperty("--tilt-y",x*9+"deg")}),f.addEventListener("pointerleave",()=>{f.style.removeProperty("--tilt-x"),f.style.removeProperty("--tilt-y")});let l;t.addEventListener("change",()=>l?.cancel()),document.addEventListener("pointerdown",p=>{let h=p.target.closest(".primary");if(!h||h.disabled||t.matches)return;let x=h.getBoundingClientRect();h.style.setProperty("--press-x",p.clientX-x.left+"px"),h.style.setProperty("--press-y",p.clientY-x.top+"px"),l?.cancel(),l=h.animate([{transform:"scale(.03)",opacity:.7},{transform:"scale(.65)",opacity:.25,offset:.6},{transform:"scale(1)",opacity:0}],{duration:520,pseudoElement:"::before",easing:"ease-out"})})}var ge={repo_a:"Ti\u1EC7m b\xE1nh tr\u1EF1c tuy\u1EBFn",repo_b:"T\u01B0 v\u1EA5n mua s\u1EAFm b\u1EB1ng AI",repo_c:"\u0110\u1EB7t s\xE2n c\u1EA7u l\xF4ng"},Ze={repo_a:"C\u1EEDa h\xE0ng c\xF3 \u0111\u0103ng k\xFD t\xE0i kho\u1EA3n v\xE0 c\xF4ng c\u1EE5 vi\u1EBFt m\xF4 t\u1EA3 s\u1EA3n ph\u1EA9m.",repo_b:"C\u1EEDa h\xE0ng c\xF4ng ngh\u1EC7 c\xF3 khung chat t\u01B0 v\u1EA5n kh\xE1ch h\xE0ng.",repo_c:"\u0110\u1EB7t s\xE2n v\xE0 t\xECm s\xE2n quanh b\u1EA1n."},Qe={loai_hinh:"lo\u1EA1i h\xECnh \u0111\u01A1n v\u1ECB",so_chu_the_luy_ke:"s\u1ED1 ch\u1EE7 th\u1EC3 l\u0169y k\u1EBF"},_e={KICH_HOAT:["C\u1EA7n r\xE0 so\xE1t","alert"],KICH_HOAT_NANG:["C\u1EA7n \u01B0u ti\xEAn r\xE0 so\xE1t","alert"],KHONG_KICH_HOAT:["Ch\u01B0a th\u1EA5y d\u1EA5u hi\u1EC7u k\xEDch ho\u1EA1t"],CAN_LUAT_SU:["C\u1EA7n \xFD ki\u1EBFn lu\u1EADt s\u01B0","warning"],CAN_NGUOI_XAC_NHAN:["C\u1EA7n x\xE1c nh\u1EADn th\xEAm","warning"],MAT_MIEN_TRU:["M\u1EA5t mi\u1EC5n tr\u1EEB","alert"],KHONG_THUOC_DIEN_MIEN:["Kh\xF4ng thu\u1ED9c di\u1EC7n mi\u1EC5n","alert"],CON_MIEN_TRU:["C\xF2n mi\u1EC5n tr\u1EEB"]},en=[["\u0110\u1ECDc schema v\xE0 c\u1EA5u h\xECnh","T\xECm b\u1EA3ng, c\u1ED9t v\xE0 ki\u1EC3u d\u1EEF li\u1EC7u."],["T\xECm l\u1EDDi g\u1ECDi API v\xE0 bi\u1EC3u m\u1EABu","Ki\u1EC3m tra \u0111\xEDch g\u1EEDi v\xE0 c\xE1ch xin \u0111\u1ED3ng \xFD."],["AI ph\xE2n lo\u1EA1i t\xEAn c\u1ED9t","Nh\u1EADn di\u1EC7n c\xE1c tr\u01B0\u1EDDng d\u1EEF li\u1EC7u c\xE1 nh\xE2n."],["AI ki\u1EC3m ch\u1EE9ng lu\u1ED3ng d\u1EEF li\u1EC7u","\u0110\u1ED1i chi\u1EBFu \u0111o\u1EA1n m\xE3 quanh l\u1EDDi g\u1ECDi API."],["\u0110\u1ED1i chi\u1EBFu quy t\u1EAFc","T\u1ED5ng h\u1EE3p k\u1EBFt lu\u1EADn v\xE0 c\u0103n c\u1EE9 cho C1, C2, C3."]];async function M(t,e){let i;if(e?.zipFile){let{zipFile:s,...a}=e;i={method:"POST",headers:{"Content-Type":"application/zip","X-LexFlow-Options":encodeURIComponent(JSON.stringify(a))},body:s}}else e!==void 0&&(i={method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(e)});let o;try{o=await fetch(t,i)}catch{throw new Error("Kh\xF4ng k\u1EBFt n\u1ED1i \u0111\u01B0\u1EE3c API. Ki\u1EC3m tra m\xE1y ch\u1EE7 v\xE0 th\u1EED l\u1EA1i.")}let r=await o.json().catch(()=>null);if(!o.ok||!r)throw new Error(r?.thong_bao||"API ch\u01B0a tr\u1EA3 v\u1EC1 d\u1EEF li\u1EC7u h\u1EE3p l\u1EC7.");return r}function H(t,e){return{loai_hinh:t.value,so_chu_the_luy_ke:e.value===""?null:e.valueAsNumber}}function nn(t,e,i){switch(t){case"demo":return{demo_repo:e.elements.namedItem("demo").value};case"github":return{github_url:e.elements.namedItem("github").value.trim()};case"json":{let o;try{o=JSON.parse(e.elements.namedItem("json").value)}catch{throw new Error("Case JSON ch\u01B0a \u0111\xFAng c\xFA ph\xE1p.")}if(!o||typeof o!="object"||Array.isArray(o))throw new Error("Case JSON ph\u1EA3i l\xE0 m\u1ED9t \u0111\u1ED1i t\u01B0\u1EE3ng.");return{case:o}}case"zip":{let o=e.elements.namedItem("zip").files[0];if(!o||!/\.zip$/i.test(o.name)||o.size>i*1024*1024)throw new Error(`Ch\u1ECDn m\u1ED9t t\u1EC7p ZIP c\xF3 dung l\u01B0\u1EE3ng t\u1ED1i \u0111a ${i} MB.`);return{zipFile:o,ten_file:o.name}}}}function tn(t){let e=t.nguon.ten;return t.nguon.loai==="demo_repo"?ge[e]||e:e||"Case JSON"}function K({types:t,initial:e={},suffix:i=""}){return n("div",{class:"field-grid",children:[n("div",{children:[n("label",{for:"entity"+i,children:"Lo\u1EA1i h\xECnh"}),n("select",{id:"entity"+i,name:"entity",defaultValue:e.loai_hinh||"khong_ro",children:t.map(o=>n("option",{value:o.ma,selected:o.ma===(e.loai_hinh||"khong_ro"),children:o.ten},o.ma))})]}),n("div",{children:[n("label",{for:"subjects"+i,children:"S\u1ED1 ch\u1EE7 th\u1EC3 l\u0169y k\u1EBF"}),n("input",{id:"subjects"+i,name:"subjects",type:"number",min:"0",max:"9007199254740991",defaultValue:e.so_chu_the_luy_ke??"",placeholder:"V\xED d\u1EE5 4200"})]})]})}var on={native:"AST chuy\xEAn bi\u1EC7t",generic:"AST t\u1ED5ng qu\xE1t",schema:"L\u01B0\u1EE3c \u0111\u1ED3 SQL",config:"C\u1EA5u h\xECnh",regex:"D\xF2 m\u1EABu",error:"L\u1ED7i c\xFA ph\xE1p",candidate:"C\u1EA7n ki\u1EC3m tra",unsupported:"Ch\u01B0a c\xF3 b\u1ED9 ph\xE2n t\xEDch",budget:"V\u01B0\u1EE3t gi\u1EDBi h\u1EA1n ph\xE2n t\xEDch"},qn={private:"T\u1EC7p ri\xEAng t\u01B0",generated:"Th\u01B0 vi\u1EC7n v\xE0 b\u1EA3n d\u1EF1ng",asset:"T\xE0i nguy\xEAn",binary:"Nh\u1ECB ph\xE2n",large:"Qu\xE1 l\u1EDBn",unreadable:"Kh\xF4ng \u0111\u1ECDc \u0111\u01B0\u1EE3c",duplicate:"Tr\xF9ng \u0111\u01B0\u1EDDng d\u1EABn",link:"Li\xEAn k\u1EBFt"};function ve({data:t}){return t?n("details",{class:"coverage",open:t.gaps>0,children:[n("summary",{children:["Ph\u1EA1m vi qu\xE9t \xB7 ",t.loaded,"/",t.total," t\u1EC7p \u0111\xE3 \u0111\u1ECDc"]}),t.frameworks.length>0&&n("p",{class:"hint",children:["D\u1EA5u hi\u1EC7u framework \xB7 ",t.frameworks.join(", ")]}),n("dl",{children:t.languages.map(e=>n("div",{children:[n("dt",{children:e.name}),n("dd",{children:Object.entries(e.methods).map(([i,o])=>o+" \xB7 "+on[i]).join(", ")})]},e.id))}),t.total>t.loaded&&n("p",{class:"hint",children:["\u0110\xE3 b\u1ECF qua \xB7 ",Object.entries(t.skipped).map(([e,i])=>(qn[e]||e)+" ("+i+")").join(", ")]}),t.skipped_examples.length>0&&n("p",{class:"hint",children:t.skipped_examples.join(", ")}),t.partial_examples?.length>0&&n("details",{children:[n("summary",{children:"M\u1ED9t s\u1ED1 t\u1EC7p c\u1EA7n \u0111\u1ED1i chi\u1EBFu"}),n("ul",{class:"data-list",children:t.partial_examples.map(e=>n("li",{children:[e.file," \xB7 ",on[e.method]]}))})]})]}):null}function be({data:t}){return n(F,{children:[t.thieu_thong_tin.length>0&&n("p",{class:"message",children:["Th\xF4ng tin c\u1EA7n b\u1ED5 sung \u2014"," ",t.thieu_thong_tin.map(e=>Qe[e]||e).join(", "),"."]}),t.canh_bao.map(e=>n("p",{class:"message",children:e}))]})}function zn({scan:t,pending:e}){let i=V(null),o=t?[...new Set([...t.loi_goi_ra_ngoai,...t.dong_y.tich_san,...t.dong_y.im_lang_dong_y,...t.cot].map(r=>r.file).filter(Boolean))].slice(0,4):[];return oe(()=>{if(o.length<2)return;let r=matchMedia("(prefers-reduced-motion: reduce)"),s;function a(){if(s?.cancel(),r.matches)return;let c=o.flatMap((m,d)=>{let u="translateY(-"+d*24+"px)";return[{transform:u,offset:d/o.length},{transform:u,offset:(d+.82)/o.length}]});c.push({transform:"translateY(-"+o.length*24+"px)",offset:1}),s=i.current.animate(c,{duration:o.length*1250,iterations:e?1/0:1})}return a(),r.addEventListener("change",a),()=>{s?.cancel(),r.removeEventListener("change",a)}},[t,e]),n("div",{class:"scan-strip","aria-hidden":"true",children:[n("div",{id:"signal",children:Array.from({length:48},(r,s)=>n("i",{style:{height:18+75*Math.sin(s*.79)**2+"%",animationDelay:-s*48+"ms"}}))}),o.length>0&&n("div",{id:"trace",children:n("div",{ref:i,children:o.concat(o[0]).map(r=>n("code",{children:r}))})})]})}function rn({scan:t,mode:e,pending:i,result:o}){let r=e==="rule";return n("aside",{class:"monitor"+(i?" scanning":""),children:[n("h2",{id:"monitor-title",children:i||"Ti\u1EBFn tr\xECnh r\xE0 so\xE1t"}),n(zn,{scan:t,pending:i}),n("ol",{class:"timeline",children:en.map(([s,a],c)=>{let d=(c===2||c===3)&&(r||t&&!t.se_gui_ra_ngoai[c===2?"model_phan_loai":"model_kiem_chung"]),u=t&&(c<2||o),f=i&&!d&&!u&&(t||c<2);return n("li",{class:d?"skipped":u?"done":f?"now":"wait",children:[n("span",{class:"dot",children:d?"\u2013":u?"\u2713":c+1}),n("div",{children:[n("strong",{children:s}),d&&n("small",{children:"B\u1ECF qua"}),f&&n("small",{class:"pulse",children:"\u0110ang ch\u1EA1y"}),n("p",{children:a})]})]},c)})}),n("p",{id:"mode-note",children:r?"Ch\u1EBF \u0111\u1ED9 b\u1ED9 quy t\u1EAFc b\u1ECF qua hai b\u01B0\u1EDBc AI.":"B\u1EA1n quy\u1EBFt \u0111\u1ECBnh g\u1EEDi d\u1EEF li\u1EC7u cho AI sau khi xem tr\u01B0\u1EDBc."})]})}function an({visible:t,config:e,pending:i,submit:o}){let[r,s]=I("demo"),[a,c]=I("rule"),[m,d]=I(""),u=m||e.defaultDemo;return n("div",{hidden:!t,children:[n("header",{class:"page-heading",children:[n("h1",{children:"R\xE0 so\xE1t m\xE3 ngu\u1ED3n"}),n("p",{children:"Truy v\u1EBFt d\u1EEF li\u1EC7u c\xE1 nh\xE2n v\xE0 ki\u1EC3m tra ngh\u0129a v\u1EE5 b\u1EA3o v\u1EC7 d\u1EEF li\u1EC7u."})]}),n("div",{class:"workspace","data-stage":"source",children:[n("section",{class:"panel enter",id:"source","aria-busy":i?"true":void 0,children:n("form",{id:"scan-form",onSubmit:f=>{f.preventDefault(),o(f.currentTarget,r,a)},children:n("fieldset",{disabled:!!i,children:[n("div",{class:"panel-body",children:[n("h2",{tabIndex:"-1",id:"source-heading",children:"Ch\u1ECDn ngu\u1ED3n m\xE3"}),n("fieldset",{class:"source-picker",children:[n("legend",{class:"sr-only",children:"Lo\u1EA1i ngu\u1ED3n"}),Object.entries({demo:"Kho demo",github:"GitHub",zip:"T\u1EC7p ZIP",json:"Case JSON"}).map(([f,l])=>n("label",{children:[n("input",{type:"radio",name:"source",value:f,checked:r===f,onChange:()=>s(f)}),n("span",{children:l})]}))]}),n("div",{class:"source-field",hidden:r!=="demo",children:[n("label",{for:"demo",children:"Kho m\xE3 m\u1EABu"}),n("select",{id:"demo",disabled:r!=="demo",value:u,onChange:f=>d(f.target.value),children:[e.repos.map(f=>n("option",{value:f.id,children:ge[f.id]||f.id})),!e.repos.length&&n("option",{value:"",children:"Ch\u01B0a c\xF3 kho demo"})]}),n("p",{class:"hint",children:Ze[u]||e.repos.find(f=>f.id===u)?.mo_ta})]}),n("div",{class:"source-field",hidden:r!=="github",children:[n("label",{for:"github",children:"URL kho GitHub c\xF4ng khai"}),n("input",{id:"github",type:"url",required:!0,disabled:r!=="github",placeholder:"https://github.com/chu-so-huu/ten-kho"})]}),n("div",{class:"source-field",hidden:r!=="zip",children:[n("label",{for:"zip",children:"T\u1EA3i kho m\xE3 d\u1EA1ng ZIP"}),n("input",{id:"zip",type:"file",accept:".zip",required:!0,disabled:r!=="zip"}),n("p",{class:"hint",children:e.maxZipMB?`T\u1ED1i \u0111a ${e.maxZipMB} MB. N\xEAn lo\u1EA1i b\u1ECF node_modules, .git v\xE0 th\u01B0 m\u1EE5c build tr\u01B0\u1EDBc khi n\xE9n.`:"Ch\u01B0a t\u1EA3i \u0111\u01B0\u1EE3c gi\u1EDBi h\u1EA1n ZIP. H\xE3y t\u1EA3i l\u1EA1i trang."})]}),n("div",{class:"source-field",hidden:r!=="json",children:[n("label",{for:"json",children:"N\u1ED9i dung case JSON"}),n("textarea",{id:"json",rows:"5",required:!0,disabled:r!=="json"}),n("p",{class:"hint",children:"Nh\u1EADp m\u1ED9t \u0111\u1ED1i t\u01B0\u1EE3ng c\xF3 c\xE1c tr\u01B0\u1EDDng mo_ta, schema v\xE0 code."})]}),n("details",{class:"business",open:matchMedia("(min-width:761px)").matches,children:[n("summary",{children:["Th\xF4ng tin \u0111\u01A1n v\u1ECB ",n("small",{children:"Kh\xF4ng b\u1EAFt bu\u1ED9c"})]}),n(K,{types:e.types})]})]}),n("div",{class:"panel-footer",children:[n("div",{children:[n("label",{for:"mode",children:"Ch\u1EBF \u0111\u1ED9 ph\xE2n t\xEDch"}),n("select",{id:"mode",value:a,onChange:f=>c(f.target.value),children:[n("option",{value:"rule",children:"B\u1ED9 quy t\u1EAFc"}),n("option",{value:"hybrid",children:e.ai})]})]}),n("button",{id:"scan-button",class:"primary",disabled:!e.ready||r==="demo"&&!u||r==="zip"&&!e.maxZipMB,children:i||"Qu\xE9t m\xE3 ngu\u1ED3n \u2192"})]})]})})}),n(rn,{mode:a,pending:i})]})]})}function sn({session:t,pending:e,go:i,analyze:o}){let{scan:r,result:s}=t,{dong_y:a,thong_ke:c,se_gui_ra_ngoai:m}=r;return n("section",{id:"preview",class:"panel enter",children:[n("div",{class:"panel-body",children:[n("h1",{tabIndex:"-1",id:"preview-heading",children:"Xem tr\u01B0\u1EDBc d\u1EEF li\u1EC7u"}),n("p",{class:"hint",children:[t.name," \xB7 ",s?"\u0110\xE3 ph\xE2n t\xEDch":"\u0110\xE3 qu\xE9t t\u0129nh, ch\u01B0a g\u1ECDi m\xF4 h\xECnh."]}),n("dl",{class:"metrics",children:[["T\u1EC7p \u0111\xE3 \u0111\u1ECDc",c.so_file],["C\u1ED9t t\xECm th\u1EA5y",c.so_cot],["L\u1EDDi g\u1ECDi c\u1EA7n ki\u1EC3m tra",c.so_loi_goi_ra_ngoai]].map(([d,u])=>n("div",{children:[n("dt",{children:d}),n("dd",{children:u})]}))}),n(ve,{data:r.coverage}),n("div",{class:"review-grid",children:[n("div",{class:"static-scan",children:[n(rn,{scan:r,result:s,pending:e,mode:r.che_do}),n("h3",{children:"Ph\xE1t hi\u1EC7n khi qu\xE9t t\u0129nh"}),n("ul",{class:"data-list",children:[r.loi_goi_ra_ngoai.map(d=>n("li",{children:[d.file,":",d.line," \u2192 ",d.dich]})),r.candidates?.map(d=>n("li",{children:[d.file,":",d.line," \xB7 \u0110o\u1EA1n m\xE3 g\u1EE3i \xFD, ch\u01B0a x\xE1c minh \u0111\u01B0\u1EE3c l\u1EDDi g\u1ECDi"]})),a.tich_san.map(d=>n("li",{children:[d.file,":",d.line," \xB7 \xD4 \u0111\u1ED3ng \xFD t\xEDch s\u1EB5n"]})),a.im_lang_dong_y.map(d=>n("li",{children:[d.file,":",d.line," \xB7 Im l\u1EB7ng \u0111\u01B0\u1EE3c coi l\xE0 \u0111\u1ED3ng \xFD"]})),n("li",{children:a.bang?"Nh\u1EADt k\xFD \u0111\u1ED3ng \xFD \xB7 "+a.bang+(a.du_3_truong?" (\u0111\u1EE7 3 tr\u01B0\u1EDDng)":" (thi\u1EBFu tr\u01B0\u1EDDng)"):"Ch\u01B0a th\u1EA5y b\u1EA3ng nh\u1EADt k\xFD \u0111\u1ED3ng \xFD."})]}),n("details",{children:[n("summary",{children:["C\xE1c c\u1ED9t d\u1EEF li\u1EC7u (",r.cot.length,")"]}),n("ul",{class:"data-list",children:r.cot.map(d=>n("li",{children:[d.table,".",d.column," ",d.file&&"\xB7 "+d.file+":"+d.line]}))})]})]}),n("div",{class:"outgoing",children:[n("h3",{children:"D\u1EEF li\u1EC7u g\u1EEDi cho m\xF4 h\xECnh"}),[["Ph\xE2n lo\u1EA1i",m.model_phan_loai],["Ki\u1EC3m ch\u1EE9ng",m.model_kiem_chung]].map(([d,u])=>u&&n("details",{open:!0,children:[n("summary",{children:[d," ",u.model]}),n("ul",{class:"data-list",children:u.noi_dung.map(f=>n("li",{children:f}))}),n("p",{children:u.kem_ten_cot_ca_nhan}),u.doan_code?.map(f=>n("details",{children:[n("summary",{children:[f.file," \xB7 d\xF2ng ",f.tu_dong,"\u2013",f.den_dong]}),n("pre",{class:"snippet",children:f.text})]}))]})),n("p",{class:"privacy",children:m.khong_gui})]})]}),n(be,{data:s||r})]}),n("div",{class:"panel-footer",children:[n("button",{onClick:()=>i("source"),children:"S\u1EEDa ngu\u1ED3n"}),n("button",{class:"primary",disabled:!!e,onClick:o,children:e||(s?"V\u1EC1 k\u1EBFt qu\u1EA3":"Ph\xE2n t\xEDch")})]})]})}var ln={C1:"Chuy\u1EC3n d\u1EEF li\u1EC7u ra n\u01B0\u1EDBc ngo\xE0i",C2:"Xin v\xE0 l\u01B0u s\u1EF1 \u0111\u1ED3ng \xFD",C3:"\u0110i\u1EC1u ki\u1EC7n mi\u1EC5n tr\u1EEB"},ye=Object.keys(ln);function cn({session:t,go:e}){return n("button",{class:"primary",onClick:()=>e(t.assessment?"summary":"questions"),children:[t.assessment?"Xem \u0111\xE1nh gi\xE1 tu\xE2n th\u1EE7":"B\u1ED5 sung th\xF4ng tin"," \u2192"]})}function dn(t,e){return t==="C1"&&e.han_chot?"M\xE3 c\xF3 lu\u1ED3ng g\u1EEDi d\u1EEF li\u1EC7u c\xE1 nh\xE2n t\u1EDBi d\u1ECBch v\u1EE5 n\u01B0\u1EDBc ngo\xE0i. C\u1EA7n ki\u1EC3m tra ho\u1EA1t \u0111\u1ED9ng th\u1EF1c t\u1EBF v\xE0 ph\u1EA1m vi \xE1p d\u1EE5ng tr\u01B0\u1EDBc khi t\xEDnh h\u1EA1n n\u1ED9p h\u1ED3 s\u01A1.":e.giai_thich}var Bn={identity_document:"\u1EA2nh gi\u1EA5y t\u1EDD \u0111\u1ECBnh danh",property_write:"G\xE1n d\u1EEF li\u1EC7u v\xE0o \u0111\u1ED1i t\u01B0\u1EE3ng",implementation:"D\u1ECBch v\u1EE5 \u0111\u01B0\u1EE3c \u0111\u0103ng k\xFD",callback_input:"D\u1EEF li\u1EC7u qua h\xE0m g\u1ECDi l\u1EA1i",endpoint:"\u0110\u1ECBa ch\u1EC9 c\u1EA5u h\xECnh",request_setup:"Chu\u1EA9n b\u1ECB y\xEAu c\u1EA7u",request:"Y\xEAu c\u1EA7u n\u1ED9i b\u1ED9",property:"Tr\u01B0\u1EDDng d\u1EEF li\u1EC7u",binding:"\u0110\u1ED1i s\u1ED1",parameter_source:"Tham s\u1ED1",source:"Ngu\u1ED3n",assignment:"G\xE1n bi\u1EBFn",transformation:"Bi\u1EBFn \u0111\u1ED5i",stringify:"Chuy\u1EC3n sang JSON",send:"G\u1EEDi \u0111i",payload:"N\u1ED9i dung g\u1EEDi",outbound_field:"Tr\u01B0\u1EDDng g\u1EEDi \u0111i",return_value:"Gi\xE1 tr\u1ECB tr\u1EA3 v\u1EC1"};function pn({finding:t}){let[e,i]=_e[t.trang_thai]||[t.trang_thai];return n("span",{class:"finding-status","data-tone":i,children:e})}function un({session:t,config:e,go:i,update:o,pending:r}){let{result:s,business:a}=t,c=s.ket_qua,m=ye.map(l=>_e[c[l].trang_thai]?.[1]),d=m.filter(l=>l==="alert").length,u=m.filter(l=>l==="warning").length,f=[d&&d+" nh\xF3m c\u1EA7n r\xE0 so\xE1t",u&&u+" nh\xF3m ch\u1EDD x\xE1c nh\u1EADn"].filter(Boolean);return n("section",{class:"panel enter",id:"results",children:[n("div",{class:"panel-body",children:[n("h1",{tabIndex:"-1",id:"results-heading",children:"K\u1EBFt qu\u1EA3 qu\xE9t m\xE3 ngu\u1ED3n"}),n("p",{class:"hint",children:[t.name," \xB7 ",s.che_do==="rule"?"B\u1ED9 quy t\u1EAFc":e.ai]}),n("div",{class:"summary",children:[n("strong",{children:f.join(" \xB7 ")||"Ch\u01B0a th\u1EA5y d\u1EA5u hi\u1EC7u c\u1EA7n x\u1EED l\xFD trong m\xE3 \u0111\xE3 qu\xE9t"}),n("div",{class:"actions",children:[n("button",{onClick:()=>i("preview"),children:"Xem l\u1EA1i d\u1EEF li\u1EC7u"}),n("button",{onClick:()=>i("source"),children:"Qu\xE9t ngu\u1ED3n kh\xE1c"})]})]}),n("div",{class:"adjust",children:[n(ve,{data:s.coverage}),n(be,{data:s}),n("details",{children:[n("summary",{children:"S\u1EEDa th\xF4ng tin \u0111\u01A1n v\u1ECB"}),n("p",{class:"hint",children:"C\u1EADp nh\u1EADt s\u1EBD t\xEDnh l\u1EA1i k\u1EBFt lu\u1EADn v\xE0 \u0111\u1EB7t l\u1EA1i c\xE2u tr\u1EA3 l\u1EDDi c\u1EE7a phi\xEAn n\xE0y."}),n("form",{onSubmit:l=>{l.preventDefault();let p=l.currentTarget.elements;o(H(p.entity,p.subjects))},children:[n(K,{types:e.types,initial:a,suffix:"-edit"}),n("button",{disabled:!!r,children:r||"C\u1EADp nh\u1EADt k\u1EBFt qu\u1EA3"})]})]},t.version)]}),n("div",{class:"findings",children:ye.map(l=>{let p=c[l],h=p.bang_chung[0];return n("article",{class:"finding",children:[n("div",{class:"finding-top",children:[n("strong",{children:l}),n(pn,{finding:p})]}),n("h2",{children:ln[l]}),n("p",{children:dn(l,p)}),h&&n("code",{class:"location",children:[h.file,":",h.line]}),n("button",{class:"detail-link","aria-label":"Xem chi ti\u1EBFt "+l,onClick:()=>i(l),children:["Xem chi ti\u1EBFt ",l,n("span",{"aria-hidden":"true",children:"\u2192"})]})]},l)})}),s.da_gui_ra_ngoai.length>0&&n("details",{children:[n("summary",{children:"N\u1ED9i dung \u0111\xE3 x\u1EED l\xFD qua m\xF4 h\xECnh"}),n("ul",{children:s.da_gui_ra_ngoai.map(l=>n("li",{children:l}))})]}),n("p",{class:"message",children:s.luu_y})]}),n("div",{class:"panel-footer",children:[n("span",{children:"Xem b\u1EB1ng ch\u1EE9ng ho\u1EB7c tr\u1EA3 l\u1EDDi c\xE2u h\u1ECFi \u0111\u1EC3 bi\u1EBFt vi\u1EC7c c\u1EA7n l\xE0m."}),n(cn,{session:t,go:i})]})]})}function mn({session:t,group:e,go:i,origin:o}){let{scan:r,result:s}=t,a=s.ket_qua[e];return n("section",{class:"evidence panel enter",children:[n("div",{class:"panel-body",children:[n("div",{class:"summary",children:[n("button",{onClick:()=>i(o),children:["\u2190 ",o==="questions"?"V\u1EC1 c\xE2u h\u1ECFi":o==="summary"?"V\u1EC1 \u0111\xE1nh gi\xE1":"V\u1EC1 k\u1EBFt qu\u1EA3"]}),n("div",{class:"actions",children:ye.map(c=>n("button",{"aria-pressed":c===e,onClick:()=>i(c),children:c}))})]}),n("div",{class:"review-grid",children:[n("div",{class:"stack",children:[n(pn,{finding:a}),n("h1",{id:"detail-heading",tabIndex:"-1",children:[e," \xB7 ",a.ten]}),n("p",{children:dn(e,a)}),a.trang_thai==="CAN_LUAT_SU"&&n("p",{class:"message",children:a.review_type==="technical"?"Ki\u1EC3m tra m\xE3 ngu\u1ED3n v\xE0 c\xE1c b\u01B0\u1EDBc truy\u1EC1n d\u1EEF li\u1EC7u c\xF2n thi\u1EBFu tr\u01B0\u1EDBc khi k\u1EBFt lu\u1EADn.":"C\u1EA7n lu\u1EADt s\u01B0 r\xE0 so\xE1t lu\u1ED3ng d\u1EEF li\u1EC7u v\xE0 ng\u1EEF c\u1EA3nh s\u1EED d\u1EE5ng tr\u01B0\u1EDBc khi k\u1EBFt lu\u1EADn."}),a.khuyen_nghi&&n("p",{class:"message",children:a.khuyen_nghi}),n("h2",{children:a.can_cu_tham_chieu?.length?"C\u0103n c\u1EE9 ph\xE1p l\xFD c\u1EA7n \u0111\u1ED1i chi\u1EBFu":"C\u0103n c\u1EE9 ph\xE1p l\xFD"}),a.can_cu_tham_chieu?.length>0&&n("p",{class:"hint",children:"C\xE1c \u0111i\u1EC1u kho\u1EA3n n\xE0y gi\xFAp ki\u1EC3m tra ngh\u0129a v\u1EE5 xin v\xE0 l\u01B0u s\u1EF1 \u0111\u1ED3ng \xFD. Ch\u01B0a c\xF3 k\u1EBFt lu\u1EADn vi ph\u1EA1m."}),a.can_cu.length||a.can_cu_tham_chieu?.length?[...a.can_cu,...a.can_cu_tham_chieu||[]].map(c=>n("section",{class:"citation",children:[n("strong",{children:c.ma}),n("p",{children:c.noi_dung})]})):n("p",{class:"hint",children:"Ch\u01B0a c\xF3 c\u0103n c\u1EE9 \u0111\u01B0\u1EE3c g\u1EAFn cho k\u1EBFt lu\u1EADn n\xE0y."}),a.han_chot&&n("p",{children:[n("b",{children:"Th\u1EDDi h\u1EA1n n\u1EBFu ph\u1EA3i n\u1ED9p"})," \xB7 ",a.han_chot]}),e!=="C1"&&a.muc_phat&&n("p",{children:[n("b",{children:"M\u1EE9c ph\u1EA1t tham kh\u1EA3o"})," \xB7 ",a.muc_phat]}),a.nhom_nhay_cam?.length>0&&n("p",{children:["Nh\xF3m nh\u1EA1y c\u1EA3m \xB7 ",a.nhom_nhay_cam.join(", ").replaceAll("_"," ")]})]}),n("div",{class:"stack",children:[n("h2",{children:"B\u1EB1ng ch\u1EE9ng trong m\xE3 ngu\u1ED3n"}),a.bang_chung.length?a.bang_chung.map(c=>n("div",{class:"code-view",children:[c.role&&n("strong",{children:c.role}),n("code",{children:[c.file,":",c.line]}),c.dich&&n("p",{children:[c.gaps?.includes("runtime_config")?"\u0110\xEDch theo c\u1EA5u h\xECnh":"\u0110\xEDch"," \xB7 ",c.dich]}),c.truong_ca_nhan?.length>0&&n("p",{children:c.truong_ca_nhan.join(", ")}),c.thieu_bang_chung&&n("p",{children:c.thieu_bang_chung}),c.snippet&&n("pre",{children:c.snippet}),c.data_flow?.length>1&&n("details",{children:[n("summary",{children:["Truy v\u1EBFt lu\u1ED3ng d\u1EEF li\u1EC7u \xB7 ",c.data_flow.length," \u0111o\u1EA1n m\xE3"]}),c.data_flow.map(m=>n("div",{children:[n("code",{children:[m.file,":",m.line," \xB7 ",Bn[m.operation]||m.operation]}),n("pre",{children:m.text})]}))]}),c.doan_ma?.length>0&&c.thieu_bang_chung&&n("details",{children:[n("summary",{children:"Tr\xEDch \u0111o\u1EA1n c\u1EA7n x\xE1c minh"}),c.doan_ma.map(m=>n("pre",{children:[m.file,":",m.line," \xB7 ",m.text]}))]})]})):n("p",{class:"hint",children:e==="C2"&&a.next_action==="confirm_basis"?"Ch\u01B0a t\xECm th\u1EA5y b\u1EA3n ghi \u0111\u1ED3ng \xFD li\xEAn quan. H\xE3y \u0111\u1ED1i chi\u1EBFu bi\u1EC3u m\u1EABu, h\u1ED3 s\u01A1 ho\u1EB7c h\u1EC7 th\u1ED1ng l\u01B0u ri\xEAng.":"Kh\xF4ng c\xF3 tr\xEDch \u0111o\u1EA1n b\u1EB1ng ch\u1EE9ng cho k\u1EBFt lu\u1EADn n\xE0y."}),e==="C3"&&n("details",{children:[n("summary",{children:"Xem to\xE0n b\u1ED9 c\u1ED9t \u0111\xE3 qu\xE9t"}),n("ul",{children:r.cot.map(c=>n("li",{children:[c.table,".",c.column]}))})]})]})]})]}),n("div",{class:"panel-footer",children:[n("button",{onClick:()=>i("results"),children:"K\u1EBFt qu\u1EA3 C1\u2013C3"}),n(cn,{session:t,go:i})]})]},e)}var xe={C1:"Chuy\u1EC3n d\u1EEF li\u1EC7u ra n\u01B0\u1EDBc ngo\xE0i",C2:"Xin v\xE0 l\u01B0u s\u1EF1 \u0111\u1ED3ng \xFD",C3:"\u0110i\u1EC1u ki\u1EC7n mi\u1EC5n tr\u1EEB"},fn="\u0110\xE1nh gi\xE1 s\u01A1 b\u1ED9 d\u1EF1a tr\xEAn m\xE3 \u0111\xE3 qu\xE9t v\xE0 th\xF4ng tin b\u1EA1n cung c\u1EA5p. LexFlow ch\u01B0a ki\u1EC3m ch\u1EE9ng h\u1ED3 s\u01A1 th\u1EF1c t\u1EBF. K\u1EBFt qu\u1EA3 kh\xF4ng thay th\u1EBF \xFD ki\u1EBFn ph\xE1p l\xFD.";function hn(t,e){let i={},o=[];for(let r of t)Object.entries(r.when).every(([s,a])=>[a].flat().includes(i[s]))&&(o.push(r),e[r.key]!==void 0&&(i[r.key]=e[r.key]));return{questions:o,answers:i}}function gn({session:t,config:e,go:i,assess:o,change:r,pending:s}){let{result:a,answers:c}=t,{questions:m}=hn(a.questions,c),d=m.filter(p=>p.options),u=d.filter(p=>c[p.key]).length,f=t.formBusiness||t.business;function l(p){let h=p.currentTarget.elements,{name:x,value:b}=p.target,g=hn(a.questions,{...c,[x]:b});r(g.answers,H(h.entity,h.subjects))}return n("form",{id:"questions",class:"panel enter guided",onInput:l,onSubmit:p=>{p.preventDefault(),o(c,f)},children:[n("div",{class:"panel-body",children:[n("button",{type:"button",onClick:()=>i("results"),children:"\u2190 K\u1EBFt qu\u1EA3 qu\xE9t"}),n("h1",{tabIndex:"-1",id:"questions-heading",children:"B\u1ED5 sung th\xF4ng tin th\u1EF1c t\u1EBF"}),n("p",{class:"hint",children:"Ch\u1ECDn \u201CCh\u01B0a r\xF5\u201D khi b\u1EA1n ch\u01B0a c\xF3 th\xF4ng tin. LexFlow s\u1EBD ch\u1EC9 ra vi\u1EC7c c\u1EA7n ki\u1EC3m tra ti\u1EBFp theo. M\u1ED7i l\u01B0\u1EE3t \u0111\xE1nh gi\xE1 d\xF9ng m\u1ED9t b\u1ED9 c\xE2u tr\u1EA3 l\u1EDDi. N\u1EBFu c\xE1c d\u1ECBch v\u1EE5 c\xF3 c\xE1ch x\u1EED l\xFD kh\xE1c nhau, h\xE3y \u0111\xE1nh gi\xE1 v\xE0 t\u1EA3i b\xE1o c\xE1o ri\xEAng cho t\u1EEBng tr\u01B0\u1EDDng h\u1EE3p."}),n("div",{class:"progress-line","aria-live":"polite",children:[n("progress",{value:u,max:d.length,"aria-label":"S\u1ED1 c\xE2u \u0111\xE3 tr\u1EA3 l\u1EDDi"}),n("strong",{children:[u,"/",d.length," c\xE2u b\u1EAFt bu\u1ED9c"]})]}),Object.entries(xe).map(([p,h])=>{let x=m.filter(g=>g.group===p);if(!x.length)return null;let b=[...new Set(a.ket_qua[p].bang_chung.map(g=>g.dich).filter(Boolean))];return n("section",{class:"guide-section",children:[n("div",{children:[n("h2",{children:[p," \xB7 ",h]}),b.length>0&&n("p",{class:"hint",children:["\u0110\xEDch trong m\xE3 \xB7 ",b.slice(0,3).join(", ")]}),n("button",{type:"button",class:"detail-link",onClick:()=>i(p),children:["Xem b\u1EB1ng ch\u1EE9ng ",p," \u2192"]})]}),n("div",{class:"stack",children:[p==="C3"&&n("div",{children:[n(K,{types:e.types,initial:f,suffix:"-guide"}),n("p",{class:"hint",children:"\u0110\u1EBFm m\u1ED7i ng\u01B0\u1EDDi m\u1ED9t l\u1EA7n trong to\xE0n b\u1ED9 th\u1EDDi gian x\u1EED l\xFD d\u1EEF li\u1EC7u. \u0110\u1EC3 tr\u1ED1ng n\u1EBFu ch\u01B0a r\xF5."})]}),x.map(g=>n("fieldset",{children:[n("legend",{children:g.title}),g.hint&&n("p",{class:"hint",id:g.key+"-help",children:g.hint}),g.options?Object.entries(g.options).map(([v,U])=>n("label",{class:"answer",children:[n("input",{type:"radio",name:g.key,required:!0,value:v,checked:c[g.key]===v,"aria-describedby":g.hint?g.key+"-help":void 0}),U]},v)):n("input",{type:"date",name:g.key,"aria-label":g.title,value:c[g.key]||"",max:a.today})]},g.key))]})]},p)})]}),n("div",{class:"panel-footer",children:[n("span",{children:"\u0110\xE1nh gi\xE1 l\u1EA1i b\u1EB1ng b\u1ED9 quy t\u1EAFc, kh\xF4ng g\u1ECDi th\xEAm AI."}),n("button",{class:"primary",disabled:!!s,children:s||"\u0110\xE1nh gi\xE1 tu\xE2n th\u1EE7 \u2192"})]})]})}function Nn(t){return[...new Set(t.bang_chung.filter(e=>e.file).map(e=>[e.file+(e.line?":"+e.line:""),e.role,e.dich,e.truong_ca_nhan?.join(", ")].filter(Boolean).join(" \xB7 ")))]}function jn(t){let{assessment:e,result:i}=t,o=["# LexFlow \xB7 B\xE1o c\xE1o tu\xE2n th\u1EE7","",t.name+" \xB7 "+e.date,"",fn,...i.canh_bao];for(let[a,c]of Object.entries(xe)){let m=e.items[a],d=Nn(i.ket_qua[a]);o.push("","## "+a+" \xB7 "+c,"","**"+m.title+"**","",m.reason,"","### Vi\u1EC7c c\u1EA7n l\xE0m",m.action,"","C\u0103n c\u1EE9 \u0111\u1ED1i chi\u1EBFu \xB7 "+m.reference,"","### Th\xF4ng tin do ng\u01B0\u1EDDi d\xF9ng cung c\u1EA5p",...e.answers.some(u=>u.group===a)?[]:["Kh\xF4ng c\xF3 c\xE2u h\u1ECFi b\u1ED5 sung cho nh\xF3m n\xE0y."],...e.answers.filter(u=>u.group===a).map(u=>"- "+u.title+" \u2014 "+u.answer),"","### B\u1EB1ng ch\u1EE9ng trong m\xE3 ngu\u1ED3n",...a==="C3"&&i.ket_qua.C3.nhom_nhay_cam?.length?["Nh\xF3m d\u1EEF li\u1EC7u \xB7 "+i.ket_qua.C3.nhom_nhay_cam.join(", ")]:[],...d.length?d.map(u=>"- "+u):["Ch\u01B0a c\xF3 v\u1ECB tr\xED c\u1EE5 th\u1EC3."])}let r=document.createElement("a"),s=o.map(a=>a.replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll("[","&#91;").replace(/[\r\n]/g," "));r.href=URL.createObjectURL(new Blob([s.join(`
`)],{type:"text/markdown;charset=utf-8"})),r.download="LexFlow-"+e.date+".md",r.click(),setTimeout(()=>URL.revokeObjectURL(r.href),1e3)}function _n({session:t,go:e}){let{assessment:i,result:o}=t;return n("section",{id:"summary",class:"panel enter guided",children:[n("div",{class:"panel-body",children:[n("button",{onClick:()=>e("questions"),children:"\u2190 S\u1EEDa c\xE2u tr\u1EA3 l\u1EDDi"}),n("h1",{id:"summary-heading",tabIndex:"-1",children:"\u0110\xE1nh gi\xE1 tu\xE2n th\u1EE7"}),n("p",{class:"hint",children:[t.name," \xB7 ",i.date]}),n("p",{class:"message",children:fn}),o.canh_bao.map(r=>n("p",{class:"hint",children:r})),Object.entries(xe).map(([r,s])=>{let a=i.items[r],c=i.answers.filter(m=>m.group===r);return n("article",{class:"guide-section",children:[n("div",{children:[n("h2",{children:[r," \xB7 ",s]}),n("p",{class:"hint",children:a.reference}),n("button",{class:"detail-link",onClick:()=>e(r),children:["Xem b\u1EB1ng ch\u1EE9ng ",r," \u2192"]})]}),n("div",{class:"stack",children:[n("strong",{class:"finding-status","data-tone":a.tone,children:a.title}),n("p",{children:a.reason}),n("div",{class:"remedy",children:[n("h3",{children:"Vi\u1EC7c c\u1EA7n l\xE0m"}),n("p",{children:a.action})]}),!!c.length&&n("details",{children:[n("summary",{children:"Th\xF4ng tin \u0111\xE3 cung c\u1EA5p"}),c.map(m=>n("p",{children:[m.title," \xB7 ",n("b",{children:m.answer})]}))]})]})]},r)})]}),n("div",{class:"panel-footer",children:[n("button",{onClick:()=>e("results"),children:"K\u1EBFt qu\u1EA3 qu\xE9t"}),n("button",{class:"primary",onClick:()=>jn(t),children:"T\u1EA3i b\xE1o c\xE1o (.md)"})]})]})}function En(){let[t,e]=I("intro"),[i,o]=I("results"),[r,s]=I([]),[a,c]=I({repos:[],types:[{ma:"khong_ro",ten:"Ch\u01B0a r\xF5"}],ai:"B\u1ED9 quy t\u1EAFc + AI"}),[m,d]=I(""),[u,f]=I(""),l=V(!1),p=V(null),h=r[0],x=["C1","C2","C3"].includes(t);oe(()=>{Je();async function _(){try{let y=await M("/api/health"),[T,L]=await Promise.allSettled([M("/api/demo-repos"),M("/api/options")]),q=T.value?.repos||[];(!T.value||!L.value)&&d("M\u1ED9t s\u1ED1 t\xF9y ch\u1ECDn ch\u01B0a t\u1EA3i \u0111\u01B0\u1EE3c. T\u1EA3i l\u1EA1i trang \u0111\u1EC3 th\u1EED l\u1EA1i."),c({ready:!0,repos:q,types:L.value?.loai_hinh||a.types,maxZipMB:L.value?.max_zip_mb,defaultDemo:q.find(O=>O.id==="repo_c")?.id||q[0]?.id,ai:y.model.provider==="fake"?"B\u1ED9 quy t\u1EAFc + AI m\xF4 ph\u1ECFng":"B\u1ED9 quy t\u1EAFc + AI"})}catch(y){d(y.message),c({...a,failed:!0})}}_()},[]),he(()=>{let _=document.getElementById((x?"detail":t)+"-heading");_&&(document.title=_.textContent+" \xB7 LexFlow",t!=="intro"&&_.focus({preventScroll:!0}),window.scrollTo(0,0))},[t,h?.version]),he(()=>{m&&document.getElementById("error").scrollIntoView({block:"nearest"}),u&&document.querySelector(".monitor.scanning")?.scrollIntoView({block:"nearest"})},[m,u]);function b(_){l.current||(["C1","C2","C3"].includes(_)&&!x&&o(t),d(""),e(_))}function g(_){s(y=>[_,...y.filter(T=>T.scan.session_id!==_.scan.session_id)].slice(0,5))}async function v(_,y){if(!l.current){l.current=!0,d(""),f(_);try{await y()}catch(T){d(T.message)}finally{l.current=!1,f("")}}}function U(_,y,T){v("\u0110ang qu\xE9t\u2026",async()=>{let L=_?.elements,q=_?H(L.entity,L.subjects):{},O=_?nn(y,_,a.maxZipMB):{demo_repo:"repo_c"};y==="json"&&q.loai_hinh==="khong_ro"&&delete q.loai_hinh;let we=await M("/api/scan",{...O,...q,che_do:T});g({scan:we,name:tn(we),version:0,time:new Date().toLocaleTimeString("vi-VN"),answers:{},business:{loai_hinh:q.loai_hinh??O.case?.loai_hinh,so_chu_the_luy_ke:q.so_chu_the_luy_ke??O.case?.so_chu_the_luy_ke}}),e("preview")})}function S(_,y={}){return M("/api/sessions/"+encodeURIComponent(h.scan.session_id)+"/"+_,y)}function P(){if(h.result)return b("results");v("\u0110ang ph\xE2n t\xEDch\u2026",async()=>{let _=await S("analyze");g({...h,result:_,business:_.business}),e("results")})}function A(_){v("\u0110ang c\u1EADp nh\u1EADt\u2026",async()=>{let y=await S("business",_);g({...h,result:y,business:_,version:h.version+1,answers:{},assessment:null,formBusiness:null})})}function E(_,y){v("\u0110ang \u0111\xE1nh gi\xE1\u2026",async()=>{let T=await S("assess",{answers:_,...y});g({...h,...T,answers:_,business:y}),e("summary")})}function B(_,y){l.current||g({...h,answers:_,formBusiness:y,assessment:null})}return n(F,{children:[n(Ge,{}),n("a",{class:"skip",href:"#main",children:"\u0110\u1EBFn n\u1ED9i dung ch\xEDnh"}),n("header",{class:"topbar",children:n("div",{class:"shell topbar-inner",children:[n("a",{class:"brand",href:"/",onClick:_=>{_.preventDefault(),b("intro")},children:[n("span",{class:"brand-mark","aria-hidden":"true"}),"LexFlow"]}),n("nav",{class:"tools","aria-label":"C\xF4ng c\u1EE5",children:[n("button",{id:"new-scan",disabled:!!u,onClick:()=>b("source"),children:"Qu\xE9t m\u1EDBi"}),n("button",{id:"recent",disabled:!!u,onClick:()=>p.current.showModal(),children:"L\u1ECBch s\u1EED phi\xEAn"}),n("button",{id:"guide",onClick:()=>document.getElementById("scope").showModal(),children:"Ph\u1EA1m vi r\xE0 so\xE1t"})]}),n("span",{class:"connection",id:"connection",role:"status","data-state":a.ready?"online":"offline",children:a.ready?"API \u0111\xE3 k\u1EBFt n\u1ED1i":a.failed?"API ch\u01B0a k\u1EBFt n\u1ED1i":"\u0110ang k\u1EBFt n\u1ED1i API"})]})}),n("main",{class:"shell",id:"main",tabIndex:"-1",children:[n("p",{id:"status",class:"sr-only",role:"status",children:u}),m&&n("p",{class:"message error",role:"alert",id:"error",children:m}),n($e,{hidden:t!=="intro",start:()=>b("source"),canDemo:a.defaultDemo==="repo_c",demo:()=>{b("source"),U(null,"demo","rule")}}),n(an,{visible:t==="source",config:a,pending:t==="source"?u:"",submit:U}),t==="preview"&&n(sn,{session:h,go:b,analyze:P,pending:u}),t==="results"&&n(un,{session:h,config:a,go:b,update:A,pending:u}),x&&n(mn,{session:h,group:t,origin:i,go:b}),t==="questions"&&n(gn,{session:h,config:a,go:b,assess:E,change:B,pending:u}),t==="summary"&&n(_n,{session:h,go:b}),n("dialog",{ref:p,id:"history","aria-labelledby":"history-title",children:[n("form",{method:"dialog",children:n("button",{children:"\u0110\xF3ng"})}),n("h2",{id:"history-title",children:"L\u1ECBch s\u1EED phi\xEAn"}),n("p",{class:"hint",children:"T\u1ED1i \u0111a 5 l\u01B0\u1EE3t qu\xE9t g\u1EA7n nh\u1EA5t trong th\u1EBB n\xE0y. T\u1EA3i l\u1EA1i trang s\u1EBD x\xF3a danh s\xE1ch."}),n("div",{id:"records",children:[!r.length&&n("p",{children:"Ch\u01B0a c\xF3 l\u01B0\u1EE3t qu\xE9t n\xE0o."}),r.map(_=>n("button",{onClick:()=>{p.current.close(),g(_),b(_.assessment?"summary":_.result?"results":"preview")},children:[_.name," \xB7 ",_.time]}))]})]})]})]})}Le(n(En,{}),document.getElementById("root"));})();
