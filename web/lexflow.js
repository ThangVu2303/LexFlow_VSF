(()=>{var Q,y,Pe,gn,E,Ce,Se,Ie,re,X,R,Ne,le,ae,se,_n,$={},J=[],vn=/acit|ex(?:s|g|n|p|$)|rph|grid|ows|mnc|ntw|ine[ch]|zoo|^ord|itera/i,ee=Array.isArray;function z(t,n){for(var i in n)t[i]=n[i];return t}function ce(t){t&&t.parentNode&&t.parentNode.removeChild(t)}function bn(t,n,i){var o,a,r,c={};for(r in n)r=="key"?o=n[r]:r=="ref"?a=n[r]:c[r]=n[r];if(arguments.length>2&&(c.children=arguments.length>3?Q.call(arguments,2):i),typeof t=="function"&&t.defaultProps!=null)for(r in t.defaultProps)c[r]===void 0&&(c[r]=t.defaultProps[r]);return G(t,c,o,a,null)}function G(t,n,i,o,a){var r={type:t,props:n,key:i,ref:o,__k:null,__:null,__b:0,__e:null,__c:null,constructor:void 0,__v:a??++Pe,__i:-1,__u:0};return a==null&&y.vnode!=null&&y.vnode(r),r}function N(t){return t.children}function Y(t,n){this.props=t,this.context=n}function D(t,n){if(n==null)return t.__?D(t.__,t.__i+1):null;for(var i;n<t.__k.length;n++)if((i=t.__k[n])!=null&&i.__e!=null)return i.__e;return typeof t.type=="function"?D(t):null}function yn(t){if(t.__P&&t.__d){var n=t.__v,i=n.__e,o=[],a=[],r=z({},n);r.__v=n.__v+1,y.vnode&&y.vnode(r),de(t.__P,r,n,t.__n,t.__P.namespaceURI,32&n.__u?[i]:null,o,i??D(n),!!(32&n.__u),a),r.__v=n.__v,r.__.__k[r.__i]=r,Ee(o,r,a),n.__e=n.__=null,r.__e!=i&&Fe(r)}}function Fe(t){if((t=t.__)!=null&&t.__c!=null)return t.__e=t.__c.base=null,t.__k.some(function(n){if(n!=null&&n.__e!=null)return t.__e=t.__c.base=n.__e}),Fe(t)}function Ue(t){(!t.__d&&(t.__d=!0)&&E.push(t)&&!Z.__r++||Ce!=y.debounceRendering)&&((Ce=y.debounceRendering)||Se)(Z)}function Z(){try{for(var t,n=1;E.length;)E.length>n&&E.sort(Ie),t=E.shift(),n=E.length,yn(t)}finally{E.length=Z.__r=0}}function ze(t,n,i,o,a,r,c,p,h,l,d){var u,s,m,f,x,v,b=o&&o.__k||J,_=n.length;for(h=xn(i,n,b,h,_),u=0;u<_;u++)(m=i.__k[u])!=null&&(s=m.__i!=-1&&b[m.__i]||$,m.__i=u,v=de(t,m,s,a,r,c,p,h,l,d),f=m.__e,m.ref&&s.ref!=m.ref&&(s.ref&&pe(s.ref,null,m),d.push(m.ref,m.__c||f,m)),x==null&&f!=null&&(x=f),4&m.__u?(h=Be(m,h,t),s.__e&&(s.__e=null)):typeof m.type=="function"&&v!==void 0?h=v:f&&(h=f.nextSibling),m.__u&=-7);return i.__e=x,h}function xn(t,n,i,o,a){var r,c,p,h,l,d=i.length,u=d,s=0;for(t.__k=new Array(a),r=0;r<a;r++)(c=n[r])!=null&&typeof c!="boolean"&&typeof c!="function"?(typeof c=="string"||typeof c=="number"||typeof c=="bigint"||c.constructor==String?c=t.__k[r]=G(null,c,null,null,null):ee(c)?c=t.__k[r]=G(N,{children:c},null,null,null):c.constructor===void 0&&c.__b>0?c=t.__k[r]=G(c.type,c.props,c.key,c.ref?c.ref:null,c.__v):t.__k[r]=c,h=r+s,c.__=t,c.__b=t.__b+1,p=null,(l=c.__i=wn(c,i,h,u))!=-1&&(u--,(p=i[l])&&(p.__u|=2)),p==null||p.__v==null?(l==-1&&(a>d?s--:a<d&&s++),typeof c.type!="function"&&(c.__u|=4)):l!=h&&(l==h-1?s--:l==h+1?s++:(l>h?s--:s++,c.__u|=4))):t.__k[r]=null;if(u)for(r=0;r<d;r++)(p=i[r])!=null&&(2&p.__u)==0&&(p.__e==o&&(o=D(p)),De(p,p));return o}function Be(t,n,i){var o,a;if(typeof t.type=="function"){for(o=t.__k,a=0;o&&a<o.length;a++)o[a]&&(o[a].__=t,n=Be(o[a],n,i));return n}t.__e!=n&&(n&&t.type&&!n.parentNode&&(n=D(t)),n=i.insertBefore(t.__e,n||null));do n=n&&n.nextSibling;while(n!=null&&n.nodeType==8);return n}function wn(t,n,i,o){var a,r,c,p=t.key,h=t.type,l=n[i],d=l!=null&&(2&l.__u)==0;if(l===null&&p==null||d&&p==l.key&&h==l.type)return i;if(o>(d?1:0)){for(a=i-1,r=i+1;a>=0||r<n.length;)if((l=n[c=a>=0?a--:r++])!=null&&(2&l.__u)==0&&p==l.key&&h==l.type)return c}return-1}function Ae(t,n,i){n[0]=="-"?t.setProperty(n,i??""):t[n]=i==null?"":typeof i!="number"||vn.test(n)?i:i+"px"}function W(t,n,i,o,a){var r,c;e:if(n=="style")if(typeof i=="string")t.style.cssText=i;else{if(typeof o=="string"&&(t.style.cssText=o=""),o)for(n in o)i&&n in i||Ae(t.style,n,"");if(i)for(n in i)o&&i[n]==o[n]||Ae(t.style,n,i[n])}else if(n[0]=="o"&&n[1]=="n")r=n!=(n=n.replace(Ne,"$1")),c=n.toLowerCase(),n=c in t||n=="onFocusOut"||n=="onFocusIn"?c.slice(2):n.slice(2),t.l||(t.l={}),t.l[n+r]=i,i?o?i[R]=o[R]:(i[R]=le,t.addEventListener(n,r?se:ae,r)):t.removeEventListener(n,r?se:ae,r);else{if(a=="http://www.w3.org/2000/svg")n=n.replace(/xlink(H|:h)/,"h").replace(/sName$/,"s");else if(n!="width"&&n!="height"&&n!="href"&&n!="list"&&n!="form"&&n!="tabIndex"&&n!="download"&&n!="rowSpan"&&n!="colSpan"&&n!="role"&&n!="popover"&&n in t)try{t[n]=i??"";break e}catch{}typeof i=="function"||(i==null||i===!1&&n[4]!="-"?t.removeAttribute(n):t.setAttribute(n,n=="popover"&&i==1?"":i))}}function Te(t){return function(n){if(this.l){var i=this.l[n.type+t];if(n[X]==null)n[X]=le++;else if(n[X]<i[R])return;return i(y.event?y.event(n):n)}}}function de(t,n,i,o,a,r,c,p,h,l){var d,u,s,m,f,x,v,b,_,A,S,I,U,j,B,g,w=n.type;if(n.constructor!==void 0)return null;128&i.__u&&(h=!!(32&i.__u),r=[p=n.__e=i.__e]),(d=y.__b)&&d(n);e:if(typeof w=="function"){u=c.length;try{if(_=n.props,A=w.prototype&&w.prototype.render,S=(d=w.contextType)&&o[d.__c],I=d?S?S.props.value:d.__:o,i.__c?b=(s=n.__c=i.__c).__=s.__E:(A?n.__c=s=new w(_,I):(n.__c=s=new Y(_,I),s.constructor=w,s.render=Cn),S&&S.sub(s),s.state||(s.state={}),s.__n=o,m=s.__d=!0,s.__h=[],s._sb=[]),A&&s.__s==null&&(s.__s=s.state),A&&w.getDerivedStateFromProps!=null&&(s.__s==s.state&&(s.__s=z({},s.__s)),z(s.__s,w.getDerivedStateFromProps(_,s.__s))),f=s.props,x=s.state,s.__v=n,m)A&&w.getDerivedStateFromProps==null&&s.componentWillMount!=null&&s.componentWillMount(),A&&s.componentDidMount!=null&&s.__h.push(s.componentDidMount);else{if(A&&w.getDerivedStateFromProps==null&&_!==f&&s.componentWillReceiveProps!=null&&s.componentWillReceiveProps(_,I),n.__v==i.__v||!s.__e&&s.shouldComponentUpdate!=null&&s.shouldComponentUpdate(_,s.__s,I)===!1){n.__v!=i.__v&&(s.props=_,s.state=s.__s,s.__d=!1),n.__e=i.__e,n.__k=i.__k,n.__k.some(function(T){T&&(T.__=n)}),J.push.apply(s.__h,s._sb),s._sb=[],s.__h.length&&c.push(s),p=D(i);break e}s.componentWillUpdate!=null&&s.componentWillUpdate(_,s.__s,I),A&&s.componentDidUpdate!=null&&s.__h.push(function(){s.componentDidUpdate(f,x,v)})}if(s.context=I,s.props=_,s.__P=t,s.__e=!1,U=y.__r,j=0,A)s.state=s.__s,s.__d=!1,U&&U(n),d=s.render(s.props,s.state,s.context),J.push.apply(s.__h,s._sb),s._sb=[];else do s.__d=!1,U&&U(n),d=s.render(s.props,s.state,s.context),s.state=s.__s;while(s.__d&&++j<25);s.state=s.__s,s.getChildContext!=null&&(o=z(z({},o),s.getChildContext())),A&&!m&&s.getSnapshotBeforeUpdate!=null&&(v=s.getSnapshotBeforeUpdate(f,x)),B=d!=null&&d.type===N&&d.key==null?je(d.props.children):d,p=ze(t,ee(B)?B:[B],n,i,o,a,r,c,p,h,l),s.base=n.__e,n.__u&=-161,s.__h.length&&c.push(s),b&&(s.__E=s.__=null)}catch(T){if(c.length=u,n.__v=null,h||r!=null){if(T.then){for(n.__u|=h?160:128;p&&p.nodeType==8&&p.nextSibling;)p=p.nextSibling;r!=null&&(r[r.indexOf(p)]=null),n.__e=p}else if(r!=null)for(g=r.length;g--;)ce(r[g])}else n.__e=i.__e;n.__k==null&&(n.__k=i.__k||[]),T.then||qe(n),y.__e(T,n,i)}}else r==null&&n.__v==i.__v?(n.__k=i.__k,n.__e=i.__e):p=n.__e=kn(i.__e,n,i,o,a,r,c,h,l);return(d=y.diffed)&&d(n),128&n.__u?void 0:p}function qe(t){t&&(t.__c&&(t.__c.__e=!0),t.__k&&t.__k.some(qe))}function Ee(t,n,i){for(var o=0;o<i.length;o++)pe(i[o],i[++o],i[++o]);y.__c&&y.__c(n,t),t.some(function(a){try{t=a.__h,a.__h=[],t.some(function(r){r.call(a)})}catch(r){y.__e(r,a.__v)}})}function je(t){return typeof t!="object"||t==null||t.__b>0?t:ee(t)?t.map(je):t.constructor!==void 0?null:z({},t)}function kn(t,n,i,o,a,r,c,p,h){var l,d,u,s,m,f,x,v=i.props||$,b=n.props,_=n.type;if(_=="svg"?a="http://www.w3.org/2000/svg":_=="math"?a="http://www.w3.org/1998/Math/MathML":a||(a="http://www.w3.org/1999/xhtml"),r!=null){for(l=0;l<r.length;l++)if((m=r[l])&&"setAttribute"in m==!!_&&(_?m.localName==_:m.nodeType==3)){t=m,r[l]=null;break}}if(t==null){if(_==null)return document.createTextNode(b);t=document.createElementNS(a,_,b.is&&b),p&&(y.__m&&y.__m(n,r),p=!1),r=null}if(_==null)v===b||p&&t.data==b||(t.data=b);else{if(r=_=="textarea"&&b.defaultValue!=null?null:r&&Q.call(t.childNodes),!p&&r!=null)for(v={},l=0;l<t.attributes.length;l++)v[(m=t.attributes[l]).name]=m.value;for(l in v)m=v[l],l=="dangerouslySetInnerHTML"?u=m:l=="children"||l in b||l=="value"&&"defaultValue"in b||l=="checked"&&"defaultChecked"in b||W(t,l,null,m,a);for(l in b)m=b[l],l=="children"?s=m:l=="dangerouslySetInnerHTML"?d=m:l=="value"?f=m:l=="checked"?x=m:p&&typeof m!="function"||v[l]===m||W(t,l,m,v[l],a);if(d)p||u&&(d.__html==u.__html||d.__html==t.innerHTML)||(t.innerHTML=d.__html),n.__k=[];else if(u&&(t.innerHTML=""),ze(n.type=="template"?t.content:t,ee(s)?s:[s],n,i,o,_=="foreignObject"?"http://www.w3.org/1999/xhtml":a,r,c,r?r[0]:i.__k&&D(i,0),p,h),r!=null)for(l=r.length;l--;)ce(r[l]);p&&_!="textarea"||(l="value",_=="progress"&&f==null?t.removeAttribute("value"):f!=null&&(f!==t[l]||_=="progress"&&!f||_=="option"&&f!=v[l])&&W(t,l,f,v[l],a),l="checked",x!=null&&x!=t[l]&&W(t,l,x,v[l],a))}return t}function pe(t,n,i){try{if(typeof t=="function"){var o=typeof t.__u=="function";o&&t.__u(),o&&n==null||(t.__u=t(n))}else t.current=n}catch(a){y.__e(a,i)}}function De(t,n,i){var o,a;if(y.unmount&&y.unmount(t),(o=t.ref)&&(o.current&&o.current!=t.__e||pe(o,null,n)),(o=t.__c)!=null){if(o.componentWillUnmount)try{o.componentWillUnmount()}catch(r){y.__e(r,n)}o.base=o.__P=o.__n=null}if(o=t.__k)for(a=0;a<o.length;a++)o[a]&&De(o[a],n,i||typeof t.type!="function");i||ce(t.__e),t.__c=t.__=t.__e=void 0}function Cn(t,n,i){return this.constructor(t,i)}function Me(t,n,i){var o,a,r,c;n==document&&(n=document.documentElement),y.__&&y.__(t,n),a=(o=typeof i=="function")?null:i&&i.__k||n.__k,r=[],c=[],de(n,t=(!o&&i||n).__k=bn(N,null,[t]),a||$,$,n.namespaceURI,!o&&i?[i]:a?null:n.firstChild?Q.call(n.childNodes):null,r,!o&&i?i:a?a.__e:n.firstChild,o,c),Ee(r,t,c),t.props.children=null}Q=J.slice,y={__e:function(t,n,i,o){for(var a,r,c;n=n.__;)if((a=n.__c)&&!a.__)try{if((r=a.constructor)&&r.getDerivedStateFromError!=null&&(a.setState(r.getDerivedStateFromError(t)),c=a.__d),a.componentDidCatch!=null&&(a.componentDidCatch(t,o||{}),c=a.__d),c)return a.__E=a}catch(p){t=p}throw t}},Pe=0,gn=function(t){return t!=null&&t.constructor===void 0},Y.prototype.setState=function(t,n){var i;i=this.__s!=null&&this.__s!=this.state?this.__s:this.__s=z({},this.state),typeof t=="function"&&(t=t(z({},i),this.props)),t&&z(i,t),t!=null&&this.__v&&(n&&this._sb.push(n),Ue(this))},Y.prototype.forceUpdate=function(t){this.__v&&(this.__e=!0,t&&this.__h.push(t),Ue(this))},Y.prototype.render=N,E=[],Se=typeof Promise=="function"?Promise.prototype.then.bind(Promise.resolve()):setTimeout,Ie=function(t,n){return t.__v.__b-n.__v.__b},Z.__r=0,re=Math.random().toString(8),X="__d"+re,R="__a"+re,Ne=/(PointerCapture)$|Capture$/i,le=0,ae=Te(!1),se=Te(!0),_n=0;var M,k,ue,Le,te=0,Ge=[],C=y,He=C.__b,Oe=C.__r,Re=C.diffed,Ve=C.__c,Ke=C.unmount,We=C.__;function ie(t,n){C.__h&&C.__h(k,t,te||n),te=0;var i=k.__H||(k.__H={__:[],__h:[]});return t>=i.__.length&&i.__.push({}),i.__[t]}function P(t){return te=1,Un(Ye,t)}function Un(t,n,i){var o=ie(M++,2);if(o.t=t,!o.__c&&(o.__=[i?i(n):Ye(void 0,n),function(p){var h=o.__N?o.__N[0]:o.__[0],l=o.t(h,p);h!==l&&(o.__N=[l,o.__[1]],o.__c.setState({}))}],o.__c=k,!k.__f)){var a=function(p,h,l){if(!o.__c.__H)return!0;var d=!1,u=o.__c.props!==p;if(o.__c.__H.__.some(function(m){if(m.__N){d=!0;var f=m.__[0];m.__=m.__N,m.__N=void 0,f!==m.__[0]&&(u=!0)}}),r){var s=r.call(this,p,h,l);return d?s||u:s}return!d||u};k.__f=!0;var r=k.shouldComponentUpdate,c=k.componentWillUpdate;k.componentWillUpdate=function(p,h,l){if(this.__e){var d=r;r=void 0,a(p,h,l),r=d}c&&c.call(this,p,h,l)},k.shouldComponentUpdate=a}return o.__N||o.__}function L(t,n){var i=ie(M++,3);!C.__s&&fe(i.__H,n)&&(i.__=t,i.u=n,k.__H.__h.push(i))}function he(t,n){var i=ie(M++,4);!C.__s&&fe(i.__H,n)&&(i.__=t,i.u=n,k.__h.push(i))}function V(t){return te=5,An(function(){return{current:t}},[])}function An(t,n){var i=ie(M++,7);return fe(i.__H,n)&&(i.__=t(),i.__H=n,i.__h=t),i.__}function Tn(){for(var t;t=Ge.shift();){var n=t.__H;if(t.__P&&n)try{n.__h.some(ne),n.__h.some(me),n.__h=[]}catch(i){n.__h=[],C.__e(i,t.__v)}}}C.__b=function(t){k=null,He&&He(t)},C.__=function(t,n){t&&n.__k&&n.__k.__m&&(t.__m=n.__k.__m),We&&We(t,n)},C.__r=function(t){Oe&&Oe(t),M=0;var n=(k=t.__c).__H;n&&(ue===k?(n.__h=[],k.__h=[],n.__.some(function(i){i.__N&&(i.__=i.__N),i.u=i.__N=void 0})):(n.__h.some(ne),n.__h.some(me),n.__h=[],M=0)),ue=k},C.diffed=function(t){Re&&Re(t);var n=t.__c;n&&n.__H&&(n.__H.__h.length&&(Ge.push(n)!==1&&Le===C.requestAnimationFrame||((Le=C.requestAnimationFrame)||Pn)(Tn)),n.__H.__.some(function(i){i.u&&(i.__H=i.u,i.u=void 0)})),ue=k=null},C.__c=function(t,n){n.some(function(i){try{i.__h.some(ne),i.__h=i.__h.filter(function(o){return!o.__||me(o)})}catch(o){n.some(function(a){a.__h&&(a.__h=[])}),n=[],C.__e(o,i.__v)}}),Ve&&Ve(t,n)},C.unmount=function(t){Ke&&Ke(t);var n,i=t.__c;i&&i.__H&&(i.__H.__.some(function(o){try{ne(o)}catch(a){n=a}}),i.__H=void 0,n&&C.__e(n,i.__v))};var Xe=typeof requestAnimationFrame=="function";function Pn(t){var n,i=function(){clearTimeout(o),Xe&&cancelAnimationFrame(n),setTimeout(t)},o=setTimeout(i,35);Xe&&(n=requestAnimationFrame(i))}function ne(t){var n=k,i=t.__c;typeof i=="function"&&(t.__c=void 0,i()),k=n}function me(t){var n=k;t.__c=t.__(),k=n}function fe(t,n){return!t||t.length!==n.length||n.some(function(i,o){return i!==t[o]})}function Ye(t,n){return typeof n=="function"?n(t):n}var Sn=0;function e(t,n,i,o,a,r){n||(n={});var c,p,h=n;if("ref"in h)for(p in h={},n)p=="ref"?c=n[p]:h[p]=n[p];var l={type:t,props:h,key:i,ref:c,__k:null,__:null,__b:0,__e:null,__c:null,constructor:void 0,__v:--Sn,__i:-1,__u:0,__source:a,__self:r};if(typeof t=="function"&&(c=t.defaultProps))for(p in c)h[p]===void 0&&(h[p]=c[p]);return y.vnode&&y.vnode(l),l}function $e(){return e("style",{children:`@font-face {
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
.confirm-label { display: flex !important; align-items: center; min-height: 44px; gap: 9px; }
.confirm-label input { width: 20px; height: 20px; flex: 0 0 20px; accent-color: var(--primary); }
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
.review-row .finding-top strong { font: 700 1rem/1.4 var(--font); }
.review-row .finding-top strong::after { display: none; }
.stack > :is(div,article,details,section) { width: 100%; }
.stack h1 { font-size: clamp(1.45rem, 2.6vw, 2rem); line-height: 1.28; }
.stack h2, .finding h2 { font-size: 1.15rem; line-height: 1.4; }
.finding { position: relative; display: flex; flex-direction: column; }
.finding .detail-link { margin-top: auto; padding: 18px 0 0; justify-content: space-between; color: var(--primary); border: 0; background: transparent; }
.detail-link::after { content: ""; position: absolute; inset: 0; border-radius: 10px; }
.detail-link:focus-visible::after { outline: 3px solid var(--primary); }
.finding .detail-link:hover { box-shadow: none; }
.finding .detail-link:active { transform: none; }
.finding > :nth-last-child(2) { margin-bottom: 16px; }
button[aria-pressed="true"] { background: var(--primary); color: white; border-color: var(--primary); }
.evidence .review-grid, #review .review-grid { margin-top: 28px; gap: 36px; }
.evidence .code-view { border-radius: 10px; }
.citation, .review-row { padding-block: 16px; border-top: 1px solid var(--edge); }
.citation strong { color: var(--primary); }
.citation p { margin-top: 8px; }
.decision, #approval { border-radius: 12px; background: var(--paper); padding: 22px; align-self: start; }
#review .panel-footer { align-items: center; }
#review .panel-footer span { flex: 1 1 290px; }
#review-heading, #draft-heading { font-size: clamp(1.65rem,3vw,2.4rem); }
@media(max-width:480px) {
  .decision, #approval { padding: 14px; }
  .evidence .review-grid, #review .review-grid { gap: 22px; }
}`})}function Je({hidden:t,start:n,demo:i,canDemo:o}){function a(r){for(let c of r.currentTarget.closest("figure").getAnimations({subtree:!0}))c instanceof CSSAnimation&&!c.effect.target.matches("figure")&&(c.currentTime=0)}return e(N,{children:[e("section",{id:"intro",hidden:t,"aria-labelledby":"intro-heading",children:[e("div",{class:"hero",children:[e("canvas",{id:"flow","aria-hidden":"true"}),e("div",{children:[e("h1",{id:"intro-heading",tabIndex:"-1",children:["D\u1EEF li\u1EC7u c\xE1 nh\xE2n ",e("em",{children:"\u0111i \u0111\xE2u"})," trong \u1EE9ng d\u1EE5ng c\u1EE7a b\u1EA1n?"]}),e("p",{children:"LexFlow \u0111\u1ECDc m\xE3 ngu\u1ED3n, l\u1EA7n theo c\xE1c l\u1EDDi g\u1ECDi API v\xE0 ch\u1EC9 ra d\xF2ng m\xE3 c\u1EA7n r\xE0 so\xE1t c\xF9ng c\u0103n c\u1EE9 ph\xE1p l\xFD li\xEAn quan."}),e("div",{class:"actions",children:[e("button",{id:"start",onClick:n,class:"primary",children:"B\u1EAFt \u0111\u1EA7u r\xE0 so\xE1t \u2192"}),e("button",{id:"example",disabled:!o,onClick:i,children:"Th\u1EED kho m\u1EABu"})]})]}),e("figure",{class:"sample",children:[e("figcaption",{children:["V\xED d\u1EE5 t\u1EEB \u1EE9ng d\u1EE5ng \u0111\u1EB7t s\xE2n c\u1EA7u l\xF4ng",e("button",{id:"replay",onClick:a,type:"button","aria-label":"Ph\xE1t l\u1EA1i hi\u1EC7u \u1EE9ng qu\xE9t m\xE3",title:"Ph\xE1t l\u1EA1i hi\u1EC7u \u1EE9ng qu\xE9t m\xE3",children:"\u21BB"})]}),e("div",{class:"code-view",children:[e("code",{children:"components/DangKyForm.tsx"}),e("pre",{children:[e("span",{children:"09"})," <label>",`
`,e("mark",{children:[e("span",{children:"10"}),' <input type="checkbox"',`
        `,'name="dong_y"'," ",e("b",{children:"defaultChecked"})," />"]}),`
`,e("span",{children:"11"})," </label>"]})]}),e("div",{class:"annotation",children:[e("strong",{children:"C2 \xB7 \xD4 \u0111\u1ED3ng \xFD \u0111\u01B0\u1EE3c t\xEDch s\u1EB5n"}),e("p",{children:"Ki\u1EC3m tra xem ng\u01B0\u1EDDi d\xF9ng c\xF3 ch\u1EE7 \u0111\u1ED9ng l\u1EF1a ch\u1ECDn tr\u01B0\u1EDBc khi \u0111\u0103ng k\xFD hay kh\xF4ng."})]})]})]}),e("div",{class:"intro-info",children:[e("div",{children:[e("h2",{children:"Ba nh\xF3m ki\u1EC3m tra"}),e("p",{children:"R\xE0 so\xE1t \u1EE9ng d\u1EE5ng Next.js v\xE0 Supabase tr\u01B0\u1EDBc khi b\xE0n giao."})]}),e("dl",{children:[e("div",{children:[e("dt",{children:"C1"}),e("dd",{children:"D\u1EEF li\u1EC7u c\xE1 nh\xE2n \u0111\u01B0\u1EE3c g\u1EEDi ra n\u01B0\u1EDBc ngo\xE0i qua d\u1ECBch v\u1EE5 n\xE0o?"})]}),e("div",{children:[e("dt",{children:"C2"}),e("dd",{children:"\u1EE8ng d\u1EE5ng xin v\xE0 l\u01B0u s\u1EF1 \u0111\u1ED3ng \xFD c\u1EE7a ng\u01B0\u1EDDi d\xF9ng ra sao?"})]}),e("div",{children:[e("dt",{children:"C3"}),e("dd",{children:"Lo\u1EA1i h\xECnh, quy m\xF4 v\xE0 d\u1EEF li\u1EC7u nh\u1EA1y c\u1EA3m \u1EA3nh h\u01B0\u1EDFng th\u1EBF n\xE0o \u0111\u1EBFn mi\u1EC5n tr\u1EEB?"})]})]})]})]}),e("dialog",{id:"scope",class:"scope","aria-labelledby":"scope-heading",children:[e("form",{method:"dialog",children:e("button",{children:"\u0110\xF3ng"})}),e("h2",{id:"scope-heading",children:"Ph\u1EA1m vi r\xE0 so\xE1t"}),e("dl",{children:[e("div",{children:[e("dt",{children:[e("code",{children:"C1"})," Chuy\u1EC3n d\u1EEF li\u1EC7u"]}),e("dd",{children:"Lu\u1ED3ng g\u1EEDi d\u1EEF li\u1EC7u c\xE1 nh\xE2n ra n\u01B0\u1EDBc ngo\xE0i."})]}),e("div",{children:[e("dt",{children:[e("code",{children:"C2"})," S\u1EF1 \u0111\u1ED3ng \xFD"]}),e("dd",{children:"C\xE1ch thu th\u1EADp v\xE0 l\u01B0u b\u1EB1ng ch\u1EE9ng \u0111\u1ED3ng \xFD."})]}),e("div",{children:[e("dt",{children:[e("code",{children:"C3"})," \u0110i\u1EC1u ki\u1EC7n mi\u1EC5n tr\u1EEB"]}),e("dd",{children:"Lo\u1EA1i h\xECnh, quy m\xF4 v\xE0 d\u1EEF li\u1EC7u nh\u1EA1y c\u1EA3m."})]})]}),e("p",{children:"K\u1EBFt lu\u1EADn c\u1EA7n \u0111\u01B0\u1EE3c ng\u01B0\u1EDDi c\xF3 chuy\xEAn m\xF4n r\xE0 so\xE1t tr\u01B0\u1EDBc khi s\u1EED d\u1EE5ng."})]})]})}function Ze(){"use strict";let t=matchMedia("(prefers-reduced-motion: reduce)"),n=matchMedia("(hover: hover) and (pointer: fine)"),i=document.getElementById("flow"),o=i.getContext("2d"),a=i.parentElement,r=!1,c,p=.5,h=.5;function l(m){let f=i.clientWidth,x=i.clientHeight,v=m/1e3;h+=(p-h)*.06,o.clearRect(0,0,f,x);let b=o.createLinearGradient(0,0,f,0);b.addColorStop(0,"rgba(204, 14, 50, 0)"),b.addColorStop(.35,"rgba(204, 14, 50, .26)"),b.addColorStop(.76,"rgba(222, 26, 57, .55)"),b.addColorStop(1,"rgba(204, 14, 50, 0)"),o.strokeStyle=b,o.lineWidth=1;for(let _=0;_<19;_++){let I=function(U){let j=Math.sin(U*7-S)*.09,B=Math.exp(-((U-h)**2)*25);return x*(.62+j+A*.2-B*(.28+.09*Math.sin(S)))},A=_/18,S=v*.85+A*2.6;o.beginPath();for(let U=0;U<=f;U+=5)o.lineTo(U,I(U/f));if(o.stroke(),_%4===0){let U=(v*.13+A)%1;o.beginPath(),o.arc(f*U,I(U),2.3,0,Math.PI*2),o.fillStyle=b,o.fill()}}c=requestAnimationFrame(l)}function d(){if(cancelAnimationFrame(c),!r||document.hidden||t.matches)return;let m=Math.min(devicePixelRatio,2);i.width=Math.round(i.clientWidth*m),i.height=Math.round(i.clientHeight*m),o.setTransform(m,0,0,m,0,0),c=requestAnimationFrame(l)}new IntersectionObserver(([m])=>{r=m.isIntersecting,d()}).observe(a),new ResizeObserver(d).observe(i),document.addEventListener("visibilitychange",d),t.addEventListener("change",d),a.addEventListener("pointermove",m=>{if(!n.matches||t.matches)return;let f=a.getBoundingClientRect();p=(m.clientX-f.left)/f.width}),a.addEventListener("pointerleave",()=>{p=.5});let u=a.querySelector(".sample");u.addEventListener("pointermove",m=>{if(!n.matches||t.matches)return;let f=u.getBoundingClientRect(),x=(m.clientX-f.left)/f.width-.5,v=(m.clientY-f.top)/f.height-.5;u.style.setProperty("--tilt-x",-v*8+"deg"),u.style.setProperty("--tilt-y",x*9+"deg")}),u.addEventListener("pointerleave",()=>{u.style.removeProperty("--tilt-x"),u.style.removeProperty("--tilt-y")});let s;t.addEventListener("change",()=>s?.cancel()),document.addEventListener("pointerdown",m=>{let f=m.target.closest(".primary");if(!f||f.disabled||t.matches)return;let x=f.getBoundingClientRect();f.style.setProperty("--press-x",m.clientX-x.left+"px"),f.style.setProperty("--press-y",m.clientY-x.top+"px"),s?.cancel(),s=f.animate([{transform:"scale(.03)",opacity:.7},{transform:"scale(.65)",opacity:.25,offset:.6},{transform:"scale(1)",opacity:0}],{duration:520,pseudoElement:"::before",easing:"ease-out"})})}var ge={repo_a:"Ti\u1EC7m b\xE1nh tr\u1EF1c tuy\u1EBFn",repo_b:"T\u01B0 v\u1EA5n mua s\u1EAFm b\u1EB1ng AI",repo_c:"\u0110\u1EB7t s\xE2n c\u1EA7u l\xF4ng"},Qe={repo_a:"C\u1EEDa h\xE0ng c\xF3 \u0111\u0103ng k\xFD t\xE0i kho\u1EA3n v\xE0 c\xF4ng c\u1EE5 vi\u1EBFt m\xF4 t\u1EA3 s\u1EA3n ph\u1EA9m.",repo_b:"C\u1EEDa h\xE0ng c\xF4ng ngh\u1EC7 c\xF3 khung chat t\u01B0 v\u1EA5n kh\xE1ch h\xE0ng.",repo_c:"\u0110\u1EB7t s\xE2n v\xE0 t\xECm s\xE2n quanh b\u1EA1n."},en={loai_hinh:"lo\u1EA1i h\xECnh \u0111\u01A1n v\u1ECB",so_chu_the_luy_ke:"s\u1ED1 ch\u1EE7 th\u1EC3 l\u0169y k\u1EBF"},_e={KICH_HOAT:["C\u1EA7n r\xE0 so\xE1t","alert"],KICH_HOAT_NANG:["C\u1EA7n \u01B0u ti\xEAn r\xE0 so\xE1t","alert"],KHONG_KICH_HOAT:["Ch\u01B0a th\u1EA5y d\u1EA5u hi\u1EC7u k\xEDch ho\u1EA1t"],CAN_LUAT_SU:["C\u1EA7n \xFD ki\u1EBFn lu\u1EADt s\u01B0","warning"],CAN_NGUOI_XAC_NHAN:["C\u1EA7n x\xE1c nh\u1EADn th\xEAm","warning"],MAT_MIEN_TRU:["M\u1EA5t mi\u1EC5n tr\u1EEB","alert"],KHONG_THUOC_DIEN_MIEN:["Kh\xF4ng thu\u1ED9c di\u1EC7n mi\u1EC5n","alert"],CON_MIEN_TRU:["C\xF2n mi\u1EC5n tr\u1EEB"]},nn=[["\u0110\u1ECDc schema v\xE0 c\u1EA5u h\xECnh","T\xECm b\u1EA3ng, c\u1ED9t v\xE0 ki\u1EC3u d\u1EEF li\u1EC7u."],["T\xECm l\u1EDDi g\u1ECDi API v\xE0 bi\u1EC3u m\u1EABu","Ki\u1EC3m tra \u0111\xEDch g\u1EEDi v\xE0 c\xE1ch xin \u0111\u1ED3ng \xFD."],["AI ph\xE2n lo\u1EA1i t\xEAn c\u1ED9t","Nh\u1EADn di\u1EC7n c\xE1c tr\u01B0\u1EDDng d\u1EEF li\u1EC7u c\xE1 nh\xE2n."],["AI ki\u1EC3m ch\u1EE9ng lu\u1ED3ng d\u1EEF li\u1EC7u","\u0110\u1ED1i chi\u1EBFu \u0111o\u1EA1n m\xE3 quanh l\u1EDDi g\u1ECDi API."],["\u0110\u1ED1i chi\u1EBFu quy t\u1EAFc","T\u1ED5ng h\u1EE3p k\u1EBFt lu\u1EADn v\xE0 c\u0103n c\u1EE9 cho C1, C2, C3."]];async function H(t,n){let i;if(n?.zipFile){let{zipFile:r,...c}=n;i={method:"POST",headers:{"Content-Type":"application/zip","X-LexFlow-Options":encodeURIComponent(JSON.stringify(c))},body:r}}else n!==void 0&&(i={method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(n)});let o;try{o=await fetch(t,i)}catch{throw new Error("Kh\xF4ng k\u1EBFt n\u1ED1i \u0111\u01B0\u1EE3c API. Ki\u1EC3m tra m\xE1y ch\u1EE7 v\xE0 th\u1EED l\u1EA1i.")}let a=await o.json().catch(()=>null);if(!o.ok||!a)throw new Error(a?.thong_bao||"API ch\u01B0a tr\u1EA3 v\u1EC1 d\u1EEF li\u1EC7u h\u1EE3p l\u1EC7.");return a}function oe(t,n){return{loai_hinh:t.value,so_chu_the_luy_ke:n.value===""?null:n.valueAsNumber}}function tn(t,n,i){switch(t){case"demo":return{demo_repo:n.elements.namedItem("demo").value};case"github":return{github_url:n.elements.namedItem("github").value.trim()};case"json":{let o;try{o=JSON.parse(n.elements.namedItem("json").value)}catch{throw new Error("Case JSON ch\u01B0a \u0111\xFAng c\xFA ph\xE1p.")}if(!o||typeof o!="object"||Array.isArray(o))throw new Error("Case JSON ph\u1EA3i l\xE0 m\u1ED9t \u0111\u1ED1i t\u01B0\u1EE3ng.");return{case:o}}case"zip":{let o=n.elements.namedItem("zip").files[0];if(!o||!/\.zip$/i.test(o.name)||o.size>i*1024*1024)throw new Error(`Ch\u1ECDn m\u1ED9t t\u1EC7p ZIP c\xF3 dung l\u01B0\u1EE3ng t\u1ED1i \u0111a ${i} MB.`);return{zipFile:o,ten_file:o.name}}}}function on(t){let n=t.nguon.ten;return t.nguon.loai==="demo_repo"?ge[n]||n:n||"Case JSON"}function ve({types:t,initial:n={},suffix:i=""}){return e("div",{class:"field-grid",children:[e("div",{children:[e("label",{for:"entity"+i,children:"Lo\u1EA1i h\xECnh"}),e("select",{id:"entity"+i,name:"entity",defaultValue:n.loai_hinh||"khong_ro",children:t.map(o=>e("option",{value:o.ma,selected:o.ma===(n.loai_hinh||"khong_ro"),children:o.ten},o.ma))})]}),e("div",{children:[e("label",{for:"subjects"+i,children:"S\u1ED1 ch\u1EE7 th\u1EC3 l\u0169y k\u1EBF"}),e("input",{id:"subjects"+i,name:"subjects",type:"number",min:"0",max:"9007199254740991",defaultValue:n.so_chu_the_luy_ke??"",placeholder:"V\xED d\u1EE5 4200"})]})]})}var rn={native:"AST chuy\xEAn bi\u1EC7t",generic:"AST t\u1ED5ng qu\xE1t",schema:"L\u01B0\u1EE3c \u0111\u1ED3 SQL",config:"C\u1EA5u h\xECnh",regex:"D\xF2 m\u1EABu",error:"L\u1ED7i c\xFA ph\xE1p",candidate:"C\u1EA7n ki\u1EC3m tra",unsupported:"Ch\u01B0a c\xF3 b\u1ED9 ph\xE2n t\xEDch",budget:"V\u01B0\u1EE3t gi\u1EDBi h\u1EA1n ph\xE2n t\xEDch"},In={private:"T\u1EC7p ri\xEAng t\u01B0",generated:"Th\u01B0 vi\u1EC7n v\xE0 b\u1EA3n d\u1EF1ng",asset:"T\xE0i nguy\xEAn",binary:"Nh\u1ECB ph\xE2n",large:"Qu\xE1 l\u1EDBn",unreadable:"Kh\xF4ng \u0111\u1ECDc \u0111\u01B0\u1EE3c",duplicate:"Tr\xF9ng \u0111\u01B0\u1EDDng d\u1EABn",link:"Li\xEAn k\u1EBFt"};function be({data:t}){return t?e("details",{class:"coverage",open:t.gaps>0,children:[e("summary",{children:["Ph\u1EA1m vi qu\xE9t \xB7 ",t.loaded,"/",t.total," t\u1EC7p \u0111\xE3 \u0111\u1ECDc"]}),t.frameworks.length>0&&e("p",{class:"hint",children:["D\u1EA5u hi\u1EC7u framework \xB7 ",t.frameworks.join(", ")]}),e("dl",{children:t.languages.map(n=>e("div",{children:[e("dt",{children:n.name}),e("dd",{children:Object.entries(n.methods).map(([i,o])=>o+" \xB7 "+rn[i]).join(", ")})]},n.id))}),t.total>t.loaded&&e("p",{class:"hint",children:["\u0110\xE3 b\u1ECF qua \xB7 ",Object.entries(t.skipped).map(([n,i])=>(In[n]||n)+" ("+i+")").join(", ")]}),t.skipped_examples.length>0&&e("p",{class:"hint",children:t.skipped_examples.join(", ")}),t.partial_examples?.length>0&&e("details",{children:[e("summary",{children:"M\u1ED9t s\u1ED1 t\u1EC7p c\u1EA7n \u0111\u1ED1i chi\u1EBFu"}),e("ul",{class:"data-list",children:t.partial_examples.map(n=>e("li",{children:[n.file," \xB7 ",rn[n.method]]}))})]})]}):null}function ye({data:t}){return e(N,{children:[t.thieu_thong_tin.length>0&&e("p",{class:"message",children:["Th\xF4ng tin c\u1EA7n b\u1ED5 sung \u2014"," ",t.thieu_thong_tin.map(n=>en[n]||n).join(", "),"."]}),t.canh_bao.map(n=>e("p",{class:"message",children:n}))]})}function Nn({scan:t,pending:n}){let i=V(null),o=t?[...new Set([...t.loi_goi_ra_ngoai,...t.dong_y.tich_san,...t.dong_y.im_lang_dong_y,...t.cot].map(a=>a.file).filter(Boolean))].slice(0,4):[];return L(()=>{if(o.length<2)return;let a=matchMedia("(prefers-reduced-motion: reduce)"),r;function c(){if(r?.cancel(),a.matches)return;let p=o.flatMap((h,l)=>{let d="translateY(-"+l*24+"px)";return[{transform:d,offset:l/o.length},{transform:d,offset:(l+.82)/o.length}]});p.push({transform:"translateY(-"+o.length*24+"px)",offset:1}),r=i.current.animate(p,{duration:o.length*1250,iterations:n?1/0:1})}return c(),a.addEventListener("change",c),()=>{r?.cancel(),a.removeEventListener("change",c)}},[t,n]),e("div",{class:"scan-strip","aria-hidden":"true",children:[e("div",{id:"signal",children:Array.from({length:48},(a,r)=>e("i",{style:{height:18+75*Math.sin(r*.79)**2+"%",animationDelay:-r*48+"ms"}}))}),o.length>0&&e("div",{id:"trace",children:e("div",{ref:i,children:o.concat(o[0]).map(a=>e("code",{children:a}))})})]})}function an({scan:t,mode:n,pending:i,result:o}){let a=n==="rule";return e("aside",{class:"monitor"+(i?" scanning":""),children:[e("h2",{id:"monitor-title",children:i||"Ti\u1EBFn tr\xECnh r\xE0 so\xE1t"}),e(Nn,{scan:t,pending:i}),e("ol",{class:"timeline",children:nn.map(([r,c],p)=>{let l=(p===2||p===3)&&(a||t&&!t.se_gui_ra_ngoai[p===2?"model_phan_loai":"model_kiem_chung"]),d=t&&(p<2||o),u=i&&!l&&!d&&(t||p<2);return e("li",{class:l?"skipped":d?"done":u?"now":"wait",children:[e("span",{class:"dot",children:l?"\u2013":d?"\u2713":p+1}),e("div",{children:[e("strong",{children:r}),l&&e("small",{children:"B\u1ECF qua"}),u&&e("small",{class:"pulse",children:"\u0110ang ch\u1EA1y"}),e("p",{children:c})]})]},p)})}),e("p",{id:"mode-note",children:a?"Ch\u1EBF \u0111\u1ED9 b\u1ED9 quy t\u1EAFc b\u1ECF qua hai b\u01B0\u1EDBc AI.":"B\u1EA1n quy\u1EBFt \u0111\u1ECBnh g\u1EEDi d\u1EEF li\u1EC7u cho AI sau khi xem tr\u01B0\u1EDBc."})]})}function sn({visible:t,config:n,pending:i,submit:o}){let[a,r]=P("demo"),[c,p]=P("rule"),[h,l]=P(""),d=h||n.defaultDemo;return e("div",{hidden:!t,children:[e("header",{class:"page-heading",children:[e("h1",{children:"R\xE0 so\xE1t m\xE3 ngu\u1ED3n"}),e("p",{children:"Truy v\u1EBFt d\u1EEF li\u1EC7u c\xE1 nh\xE2n v\xE0 ki\u1EC3m tra ngh\u0129a v\u1EE5 b\u1EA3o v\u1EC7 d\u1EEF li\u1EC7u."})]}),e("div",{class:"workspace","data-stage":"source",children:[e("section",{class:"panel enter",id:"source","aria-busy":i?"true":void 0,children:e("form",{id:"scan-form",onSubmit:u=>{u.preventDefault(),o(u.currentTarget,a,c)},children:e("fieldset",{disabled:!!i,children:[e("div",{class:"panel-body",children:[e("h2",{tabIndex:"-1",id:"source-heading",children:"Ch\u1ECDn ngu\u1ED3n m\xE3"}),e("fieldset",{class:"source-picker",children:[e("legend",{class:"sr-only",children:"Lo\u1EA1i ngu\u1ED3n"}),Object.entries({demo:"Kho demo",github:"GitHub",zip:"T\u1EC7p ZIP",json:"Case JSON"}).map(([u,s])=>e("label",{children:[e("input",{type:"radio",name:"source",value:u,checked:a===u,onChange:()=>r(u)}),e("span",{children:s})]}))]}),e("div",{class:"source-field",hidden:a!=="demo",children:[e("label",{for:"demo",children:"Kho m\xE3 m\u1EABu"}),e("select",{id:"demo",disabled:a!=="demo",value:d,onChange:u=>l(u.target.value),children:[n.repos.map(u=>e("option",{value:u.id,children:ge[u.id]||u.id})),!n.repos.length&&e("option",{value:"",children:"Ch\u01B0a c\xF3 kho demo"})]}),e("p",{class:"hint",children:Qe[d]||n.repos.find(u=>u.id===d)?.mo_ta})]}),e("div",{class:"source-field",hidden:a!=="github",children:[e("label",{for:"github",children:"URL kho GitHub c\xF4ng khai"}),e("input",{id:"github",type:"url",required:!0,disabled:a!=="github",placeholder:"https://github.com/chu-so-huu/ten-kho"})]}),e("div",{class:"source-field",hidden:a!=="zip",children:[e("label",{for:"zip",children:"T\u1EA3i kho m\xE3 d\u1EA1ng ZIP"}),e("input",{id:"zip",type:"file",accept:".zip",required:!0,disabled:a!=="zip"}),e("p",{class:"hint",children:n.maxZipMB?`T\u1ED1i \u0111a ${n.maxZipMB} MB. N\xEAn lo\u1EA1i b\u1ECF node_modules, .git v\xE0 th\u01B0 m\u1EE5c build tr\u01B0\u1EDBc khi n\xE9n.`:"Ch\u01B0a t\u1EA3i \u0111\u01B0\u1EE3c gi\u1EDBi h\u1EA1n ZIP. H\xE3y t\u1EA3i l\u1EA1i trang."})]}),e("div",{class:"source-field",hidden:a!=="json",children:[e("label",{for:"json",children:"N\u1ED9i dung case JSON"}),e("textarea",{id:"json",rows:"5",required:!0,disabled:a!=="json"}),e("p",{class:"hint",children:"Nh\u1EADp m\u1ED9t \u0111\u1ED1i t\u01B0\u1EE3ng c\xF3 c\xE1c tr\u01B0\u1EDDng mo_ta, schema v\xE0 code."})]}),e("details",{class:"business",open:matchMedia("(min-width:761px)").matches,children:[e("summary",{children:["Th\xF4ng tin \u0111\u01A1n v\u1ECB ",e("small",{children:"Kh\xF4ng b\u1EAFt bu\u1ED9c"})]}),e(ve,{types:n.types})]})]}),e("div",{class:"panel-footer",children:[e("div",{children:[e("label",{for:"mode",children:"Ch\u1EBF \u0111\u1ED9 ph\xE2n t\xEDch"}),e("select",{id:"mode",value:c,onChange:u=>p(u.target.value),children:[e("option",{value:"rule",children:"B\u1ED9 quy t\u1EAFc"}),e("option",{value:"hybrid",children:n.ai})]})]}),e("button",{id:"scan-button",class:"primary",disabled:!n.ready||a==="demo"&&!d||a==="zip"&&!n.maxZipMB,children:i||"Qu\xE9t m\xE3 ngu\u1ED3n \u2192"})]})]})})}),e(an,{mode:c,pending:i})]})]})}function ln({session:t,pending:n,go:i,analyze:o}){let{scan:a,result:r}=t,{dong_y:c,thong_ke:p,se_gui_ra_ngoai:h}=a;return e("section",{id:"preview",class:"panel enter",children:[e("div",{class:"panel-body",children:[e("h1",{tabIndex:"-1",id:"preview-heading",children:"Xem tr\u01B0\u1EDBc d\u1EEF li\u1EC7u"}),e("p",{class:"hint",children:[t.name," \xB7 ",r?"\u0110\xE3 ph\xE2n t\xEDch":"\u0110\xE3 qu\xE9t t\u0129nh, ch\u01B0a g\u1ECDi m\xF4 h\xECnh."]}),e("dl",{class:"metrics",children:[["T\u1EC7p \u0111\xE3 \u0111\u1ECDc",p.so_file],["C\u1ED9t t\xECm th\u1EA5y",p.so_cot],["L\u1EDDi g\u1ECDi c\u1EA7n ki\u1EC3m tra",p.so_loi_goi_ra_ngoai]].map(([l,d])=>e("div",{children:[e("dt",{children:l}),e("dd",{children:d})]}))}),e(be,{data:a.coverage}),e("div",{class:"review-grid",children:[e("div",{class:"static-scan",children:[e(an,{scan:a,result:r,pending:n,mode:a.che_do}),e("h3",{children:"Ph\xE1t hi\u1EC7n khi qu\xE9t t\u0129nh"}),e("ul",{class:"data-list",children:[a.loi_goi_ra_ngoai.map(l=>e("li",{children:[l.file,":",l.line," \u2192 ",l.dich]})),a.candidates?.map(l=>e("li",{children:[l.file,":",l.line," \xB7 \u0110o\u1EA1n m\xE3 g\u1EE3i \xFD, ch\u01B0a x\xE1c minh \u0111\u01B0\u1EE3c l\u1EDDi g\u1ECDi"]})),c.tich_san.map(l=>e("li",{children:[l.file,":",l.line," \xB7 \xD4 \u0111\u1ED3ng \xFD t\xEDch s\u1EB5n"]})),c.im_lang_dong_y.map(l=>e("li",{children:[l.file,":",l.line," \xB7 Im l\u1EB7ng \u0111\u01B0\u1EE3c coi l\xE0 \u0111\u1ED3ng \xFD"]})),e("li",{children:c.bang?"Nh\u1EADt k\xFD \u0111\u1ED3ng \xFD \xB7 "+c.bang+(c.du_3_truong?" (\u0111\u1EE7 3 tr\u01B0\u1EDDng)":" (thi\u1EBFu tr\u01B0\u1EDDng)"):"Ch\u01B0a th\u1EA5y b\u1EA3ng nh\u1EADt k\xFD \u0111\u1ED3ng \xFD."})]}),e("details",{children:[e("summary",{children:["C\xE1c c\u1ED9t d\u1EEF li\u1EC7u (",a.cot.length,")"]}),e("ul",{class:"data-list",children:a.cot.map(l=>e("li",{children:[l.table,".",l.column," ",l.file&&"\xB7 "+l.file+":"+l.line]}))})]})]}),e("div",{class:"outgoing",children:[e("h3",{children:"D\u1EEF li\u1EC7u g\u1EEDi cho m\xF4 h\xECnh"}),[["Ph\xE2n lo\u1EA1i",h.model_phan_loai],["Ki\u1EC3m ch\u1EE9ng",h.model_kiem_chung]].map(([l,d])=>d&&e("details",{open:!0,children:[e("summary",{children:[l," ",d.model]}),e("ul",{class:"data-list",children:d.noi_dung.map(u=>e("li",{children:u}))}),e("p",{children:d.kem_ten_cot_ca_nhan}),d.doan_code?.map(u=>e("details",{children:[e("summary",{children:[u.file," \xB7 d\xF2ng ",u.tu_dong,"\u2013",u.den_dong]}),e("pre",{class:"snippet",children:u.text})]}))]})),e("p",{class:"privacy",children:h.khong_gui})]})]}),e(ye,{data:r||a})]}),e("div",{class:"panel-footer",children:[e("button",{onClick:()=>i("source"),children:"S\u1EEDa ngu\u1ED3n"}),e("button",{class:"primary",disabled:!!n,onClick:o,children:n||(r?"V\u1EC1 k\u1EBFt qu\u1EA3":"Ph\xE2n t\xEDch")})]})]})}var xe={C1:"Chuy\u1EC3n d\u1EEF li\u1EC7u ra n\u01B0\u1EDBc ngo\xE0i",C2:"Xin v\xE0 l\u01B0u s\u1EF1 \u0111\u1ED3ng \xFD",C3:"\u0110i\u1EC1u ki\u1EC7n mi\u1EC5n tr\u1EEB"},K=Object.keys(xe),Fn=["Ch\u1EE7 doanh nghi\u1EC7p, ng\u01B0\u1EDDi \u0111\u1EA1i di\u1EC7n","Freelancer, agency b\xE0n giao app","Tech lead","C\xE1n b\u1ED9 ph\xE1p ch\u1EBF"],zn={accept:"\u0110\xE3 x\xE1c nh\u1EADn",reject:"\u0110\xE3 b\xE1c b\u1ECF"};function cn(t){return!["KHONG_KICH_HOAT","CON_MIEN_TRU"].includes(t.trang_thai)}var Bn={identity_document:"\u1EA2nh gi\u1EA5y t\u1EDD \u0111\u1ECBnh danh",property_write:"G\xE1n d\u1EEF li\u1EC7u v\xE0o \u0111\u1ED1i t\u01B0\u1EE3ng",implementation:"D\u1ECBch v\u1EE5 \u0111\u01B0\u1EE3c \u0111\u0103ng k\xFD",callback_input:"D\u1EEF li\u1EC7u qua h\xE0m g\u1ECDi l\u1EA1i",endpoint:"\u0110\u1ECBa ch\u1EC9 c\u1EA5u h\xECnh",request_setup:"Chu\u1EA9n b\u1ECB y\xEAu c\u1EA7u",request:"Y\xEAu c\u1EA7u n\u1ED9i b\u1ED9",property:"Tr\u01B0\u1EDDng d\u1EEF li\u1EC7u",binding:"\u0110\u1ED1i s\u1ED1",parameter_source:"Tham s\u1ED1",source:"Ngu\u1ED3n",assignment:"G\xE1n bi\u1EBFn",transformation:"Bi\u1EBFn \u0111\u1ED5i",stringify:"Chuy\u1EC3n sang JSON",send:"G\u1EEDi \u0111i",payload:"N\u1ED9i dung g\u1EEDi",outbound_field:"Tr\u01B0\u1EDDng g\u1EEDi \u0111i",return_value:"Gi\xE1 tr\u1ECB tr\u1EA3 v\u1EC1"};function we({finding:t}){let[n,i]=_e[t.trang_thai]||[t.trang_thai];return e("span",{class:"finding-status","data-tone":i,children:n})}function dn({session:t,config:n,go:i,update:o,pending:a}){let{result:r,business:c,review:p}=t,h=r.ket_qua,l=K.map(m=>_e[h[m].trang_thai]?.[1]),d=l.filter(m=>m==="alert").length,u=l.filter(m=>m==="warning").length,s=[d&&d+" nh\xF3m c\u1EA7n r\xE0 so\xE1t",u&&u+" nh\xF3m ch\u1EDD x\xE1c nh\u1EADn"].filter(Boolean);return e("section",{class:"panel enter",id:"results",children:[e("div",{class:"panel-body",children:[e("h1",{tabIndex:"-1",id:"results-heading",children:"K\u1EBFt qu\u1EA3 r\xE0 so\xE1t"}),e("p",{class:"hint",children:[t.name," \xB7 ",r.che_do==="rule"?"B\u1ED9 quy t\u1EAFc":n.ai]}),e("div",{class:"summary",children:[e("strong",{children:s.join(" \xB7 ")||"Ch\u01B0a th\u1EA5y d\u1EA5u hi\u1EC7u c\u1EA7n x\u1EED l\xFD trong m\xE3 \u0111\xE3 qu\xE9t"}),e("div",{class:"actions",children:[e("button",{onClick:()=>i("preview"),children:"Xem l\u1EA1i d\u1EEF li\u1EC7u"}),e("button",{onClick:()=>i("source"),children:"Qu\xE9t ngu\u1ED3n kh\xE1c"})]})]}),e("div",{class:"adjust",children:[e(be,{data:r.coverage}),e(ye,{data:r}),e("details",{children:[e("summary",{children:"S\u1EEDa th\xF4ng tin \u0111\u01A1n v\u1ECB"}),e("p",{class:"hint",children:"C\u1EADp nh\u1EADt s\u1EBD t\xEDnh l\u1EA1i k\u1EBFt lu\u1EADn v\xE0 \u0111\u1EB7t l\u1EA1i ph\u1EA7n duy\u1EC7t c\u1EE7a phi\xEAn n\xE0y."}),e("form",{onSubmit:m=>{m.preventDefault();let f=m.currentTarget.elements;o(oe(f.entity,f.subjects))},children:[e(ve,{types:n.types,initial:c,suffix:"-edit"}),e("button",{disabled:!!a,children:a||"C\u1EADp nh\u1EADt k\u1EBFt lu\u1EADn"})]})]},t.version)]}),e("div",{class:"findings",children:K.map(m=>{let f=h[m],x=f.bang_chung[0];return e("article",{class:"finding",children:[e("div",{class:"finding-top",children:[e("strong",{children:m}),e(we,{finding:f})]}),e("h2",{children:xe[m]}),e("p",{children:f.giai_thich}),x&&e("code",{class:"location",children:[x.file,":",x.line]}),p.decisions[m]&&e("strong",{children:zn[p.decisions[m]]}),e("button",{class:"detail-link","aria-label":"Xem chi ti\u1EBFt "+m,onClick:()=>i(m),children:["Xem chi ti\u1EBFt ",m,e("span",{"aria-hidden":"true",children:"\u2192"})]})]},m)})}),r.da_gui_ra_ngoai.length>0&&e("details",{children:[e("summary",{children:"N\u1ED9i dung \u0111\xE3 x\u1EED l\xFD qua m\xF4 h\xECnh"}),e("ul",{children:r.da_gui_ra_ngoai.map(m=>e("li",{children:m}))})]}),e("p",{class:"message",children:r.luu_y})]}),e("div",{class:"panel-footer",children:[e("span",{children:"M\u1EDF t\u1EEBng nh\xF3m \u0111\u1EC3 xem c\u0103n c\u1EE9 v\xE0 b\u1EB1ng ch\u1EE9ng."}),e("button",{class:"primary",onClick:()=>i("review"),children:"Sang c\u1ED5ng duy\u1EC7t \u2192"})]})]})}function pn({decision:t}){return t==="reject"?e("p",{class:"message",children:"B\u1EA1n \u0111\xE3 b\xE1c b\u1ECF ph\xE1t hi\u1EC7n n\xE0y. B\u1EA3n nh\xE1p v\u1EABn d\xF9ng k\u1EBFt lu\u1EADn c\u1EE7a b\u1ED9 quy t\u1EAFc. Quy\u1EBFt \u0111\u1ECBnh ch\u1EC9 \u0111\u01B0\u1EE3c l\u01B0u trong phi\xEAn tr\xEAn tr\xECnh duy\u1EC7t."}):null}function un({session:t,group:n,go:i,change:o,origin:a}){let{scan:r,result:c,review:p}=t,h=c.ket_qua[n],l=p.decisions[n];function d(u){l!==u&&o({decisions:{...p.decisions,[n]:u},read:{...p.read,[n]:!1},ack:!1})}return e("section",{class:"evidence panel enter",children:[e("div",{class:"panel-body",children:[e("div",{class:"summary",children:[e("button",{onClick:()=>i(a),children:["\u2190 ",a==="review"?"V\u1EC1 c\u1ED5ng duy\u1EC7t":"V\u1EC1 k\u1EBFt qu\u1EA3"]}),e("div",{class:"actions",children:K.map(u=>e("button",{"aria-pressed":u===n,onClick:()=>i(u),children:u}))})]}),e("div",{class:"review-grid",children:[e("div",{class:"stack",children:[e(we,{finding:h}),e("h1",{id:"detail-heading",tabIndex:"-1",children:[n," \xB7 ",h.ten]}),e("p",{children:h.giai_thich}),h.trang_thai==="CAN_LUAT_SU"&&e("p",{class:"message",children:h.review_type==="technical"?"Ki\u1EC3m tra m\xE3 ngu\u1ED3n v\xE0 c\xE1c b\u01B0\u1EDBc truy\u1EC1n d\u1EEF li\u1EC7u c\xF2n thi\u1EBFu tr\u01B0\u1EDBc khi k\u1EBFt lu\u1EADn.":"C\u1EA7n lu\u1EADt s\u01B0 r\xE0 so\xE1t lu\u1ED3ng d\u1EEF li\u1EC7u v\xE0 ng\u1EEF c\u1EA3nh s\u1EED d\u1EE5ng tr\u01B0\u1EDBc khi k\u1EBFt lu\u1EADn."}),e("h2",{children:"C\u0103n c\u1EE9 ph\xE1p l\xFD"}),h.can_cu.length?h.can_cu.map(u=>e("section",{class:"citation",children:[e("strong",{children:u.ma}),e("p",{children:u.noi_dung})]})):e("p",{class:"hint",children:"Ch\u01B0a c\xF3 c\u0103n c\u1EE9 \u0111\u01B0\u1EE3c g\u1EAFn cho k\u1EBFt lu\u1EADn n\xE0y."}),h.han_chot&&e("p",{children:[e("b",{children:"Th\u1EDDi h\u1EA1n"})," \xB7 ",h.han_chot]}),h.muc_phat&&e("p",{children:[e("b",{children:"M\u1EE9c ph\u1EA1t tham kh\u1EA3o"})," \xB7 ",h.muc_phat]}),h.nhom_nhay_cam?.length>0&&e("p",{children:["Nh\xF3m nh\u1EA1y c\u1EA3m \xB7 ",h.nhom_nhay_cam.join(", ").replaceAll("_"," ")]})]}),e("div",{class:"stack",children:[e("h2",{children:"B\u1EB1ng ch\u1EE9ng trong m\xE3 ngu\u1ED3n"}),h.bang_chung.length?h.bang_chung.map(u=>e("div",{class:"code-view",children:[e("code",{children:[u.file,":",u.line]}),u.dich&&e("p",{children:[u.gaps?.includes("runtime_config")?"\u0110\xEDch theo c\u1EA5u h\xECnh":"\u0110\xEDch"," \xB7 ",u.dich]}),u.truong_ca_nhan?.length>0&&e("p",{children:u.truong_ca_nhan.join(", ")}),u.thieu_bang_chung&&e("p",{children:u.thieu_bang_chung}),u.snippet&&e("pre",{children:u.snippet}),u.data_flow?.length>1&&e("details",{children:[e("summary",{children:["Truy v\u1EBFt lu\u1ED3ng d\u1EEF li\u1EC7u \xB7 ",u.data_flow.length," \u0111o\u1EA1n m\xE3"]}),u.data_flow.map(s=>e("div",{children:[e("code",{children:[s.file,":",s.line," \xB7 ",Bn[s.operation]||s.operation]}),e("pre",{children:s.text})]}))]}),u.doan_ma?.length>0&&u.thieu_bang_chung&&e("details",{children:[e("summary",{children:"Tr\xEDch \u0111o\u1EA1n c\u1EA7n x\xE1c minh"}),u.doan_ma.map(s=>e("pre",{children:[s.file,":",s.line," \xB7 ",s.text]}))]})]})):e("p",{class:"hint",children:n==="C2"&&h.next_action==="confirm_basis"?"Ch\u01B0a t\xECm th\u1EA5y b\u1EA3n ghi \u0111\u1ED3ng \xFD li\xEAn quan. H\xE3y \u0111\u1ED1i chi\u1EBFu bi\u1EC3u m\u1EABu, h\u1ED3 s\u01A1 ho\u1EB7c h\u1EC7 th\u1ED1ng l\u01B0u ri\xEAng.":"Kh\xF4ng c\xF3 tr\xEDch \u0111o\u1EA1n b\u1EB1ng ch\u1EE9ng cho k\u1EBFt lu\u1EADn n\xE0y."}),n==="C3"&&e("details",{children:[e("summary",{children:"Xem to\xE0n b\u1ED9 c\u1ED9t \u0111\xE3 qu\xE9t"}),e("ul",{children:r.cot.map(u=>e("li",{children:[u.table,".",u.column]}))})]}),cn(h)&&e("div",{class:"stack decision",children:[e("h3",{children:"B\u1EA1n \u0111\u1ED3ng \xFD v\u1EDBi ph\xE1t hi\u1EC7n n\xE0y kh\xF4ng?"}),e("div",{class:"actions",children:[e("button",{"aria-pressed":l==="accept",onClick:()=>d("accept"),children:l==="accept"?"\u2713 \u0110\xE3 x\xE1c nh\u1EADn":"X\xE1c nh\u1EADn"}),e("button",{"aria-pressed":l==="reject",onClick:()=>d("reject"),children:l==="reject"?"\u0110\xE3 b\xE1c b\u1ECF":"B\xE1c b\u1ECF"})]}),e(pn,{decision:l})]})]})]})]}),e("div",{class:"panel-footer",children:[e("button",{onClick:()=>i("results"),children:"K\u1EBFt qu\u1EA3 C1\u2013C3"}),e("button",{class:"primary",onClick:()=>i("review"),children:"Sang c\u1ED5ng duy\u1EC7t \u2192"})]})]},n)}function mn({session:t,change:n,go:i,confirm:o,pending:a}){let{result:r,review:c}=t,p=K.filter(d=>cn(r.ket_qua[d])),h=p.filter(d=>c.read[d]).length,l=h===p.length&&c.name.trim()&&c.role&&c.ack&&!a;return e("section",{id:"review",class:"panel enter",children:[e("div",{class:"panel-body",children:[e("button",{onClick:()=>i("results"),children:"\u2190 V\u1EC1 k\u1EBFt qu\u1EA3"}),e("h1",{id:"review-heading",tabIndex:"-1",children:"C\u1ED5ng duy\u1EC7t k\u1EBFt lu\u1EADn"}),e("p",{children:[t.name," \xB7 \u0110\xE3 \u0111\u1ECDc ",h,"/",p.length," ph\xE1t hi\u1EC7n c\u1EA7n duy\u1EC7t"]}),e("div",{class:"review-grid",children:[e("div",{class:"stack",children:[e("h2",{children:"Ph\xE1t hi\u1EC7n c\u1EA7n xem l\u1EA1i"}),!p.length&&e("p",{children:"Kh\xF4ng c\xF3 ph\xE1t hi\u1EC7n c\u1EA7n \u0111\xE1nh d\u1EA5u \u0111\xE3 \u0111\u1ECDc."}),p.map(d=>{let u=r.ket_qua[d];return e("article",{class:"stack review-row",children:[e("div",{class:"finding-top",children:[e("strong",{children:[d," \xB7 ",xe[d]]}),e(we,{finding:u})]}),e("p",{children:u.giai_thich}),e(pn,{decision:c.decisions[d]}),c.decisions[d]==="accept"&&e("p",{children:"\u0110\xE3 x\xE1c nh\u1EADn \u1EDF m\xE0n chi ti\u1EBFt."}),e("div",{class:"actions",children:[e("button",{onClick:()=>i(d),children:["B\u1EB1ng ch\u1EE9ng ",d]}),e("label",{class:"confirm-label",children:[e("input",{type:"checkbox",checked:!!c.read[d],onChange:s=>n({read:{...c.read,[d]:s.target.checked},ack:!1})}),"\u0110\xE3 \u0111\u1ECDc ",d]})]})]})})]}),e("form",{id:"approval",class:"stack",onSubmit:d=>{d.preventDefault(),l&&o()},children:[e("h2",{children:"Ng\u01B0\u1EDDi ch\u1ECBu tr\xE1ch nhi\u1EC7m"}),e("div",{children:[e("label",{for:"reviewer",children:"H\u1ECD v\xE0 t\xEAn"}),e("input",{id:"reviewer",required:!0,value:c.name,onInput:d=>n({name:d.target.value})})]}),e("div",{children:[e("label",{for:"role",children:"Vai tr\xF2"}),e("select",{id:"role",required:!0,value:c.role,onChange:d=>n({role:d.target.value}),children:[e("option",{value:"",children:"Ch\u1ECDn vai tr\xF2"}),Fn.map(d=>e("option",{children:d}))]})]}),e("label",{class:"confirm-label",children:[e("input",{type:"checkbox",checked:c.ack,onChange:d=>n({ack:d.target.checked})}),"T\xF4i \u0111\xE3 \u0111\u1ECDc b\u1EB1ng ch\u1EE9ng v\xE0 ch\u1ECBu tr\xE1ch nhi\u1EC7m v\u1EC1 vi\u1EC7c s\u1EED d\u1EE5ng b\u1EA3n nh\xE1p."]}),e("p",{class:"hint",children:"T\xEAn, vai tr\xF2 v\xE0 l\u1EF1a ch\u1ECDn duy\u1EC7t ch\u1EC9 l\u01B0u trong th\u1EBB n\xE0y. B\u1EA3n nh\xE1p d\u1EF1a tr\xEAn k\u1EBFt lu\u1EADn m\u1EDBi nh\u1EA5t c\u1EE7a b\u1ED9 quy t\u1EAFc."})]})]})]}),e("div",{class:"panel-footer",children:[e("span",{children:l?"S\u1EB5n s\xE0ng t\u1EA1o b\u1EA3n nh\xE1p.":"\u0110\xE1nh d\u1EA5u \u0111\xE3 \u0111\u1ECDc, \u0111i\u1EC1n t\xEAn, ch\u1ECDn vai tr\xF2 v\xE0 x\xE1c nh\u1EADn tr\xE1ch nhi\u1EC7m."}),e("button",{form:"approval",class:"primary",disabled:!l,children:a||"X\xE1c nh\u1EADn k\u1EBFt lu\u1EADn"})]})]})}function hn({session:t,go:n}){let{draft:i}=t,[o,a]=P("");return L(()=>{let r=URL.createObjectURL(new Blob([i.ban_nhap_markdown],{type:"text/markdown;charset=utf-8"}));return a(r),()=>URL.revokeObjectURL(r)},[i]),e("section",{id:"draft",class:"panel enter",children:[e("div",{class:"panel-body",children:[e("h1",{id:"draft-heading",tabIndex:"-1",children:"B\u1EA3n nh\xE1p h\u1ED3 s\u01A1 \u0111\xE1nh gi\xE1 t\xE1c \u0111\u1ED9ng"}),e("p",{children:["Ng\u01B0\u1EDDi duy\u1EC7t \xB7 ",i.name," \xB7 ",i.role," \xB7 ",i.time]}),K.filter(r=>i.decisions[r]==="reject").map(r=>e("p",{class:"message",children:[r," \u0111\xE3 b\u1ECB b\xE1c b\u1ECF trong phi\xEAn. B\u1EA3n nh\xE1p v\u1EABn d\xF9ng k\u1EBFt lu\u1EADn c\u1EE7a b\u1ED9 quy t\u1EAFc."]})),e("pre",{class:"draft-text",children:i.ban_nhap_markdown})]}),e("div",{class:"panel-footer",children:[e("button",{onClick:()=>n("results"),children:"Xem l\u1EA1i k\u1EBFt qu\u1EA3"}),e("a",{class:"download primary",href:o,download:"LexFlow-DPIA-ban-nhap.md",children:"T\u1EA3i b\u1EA3n nh\xE1p (.md)"})]})]})}function fn(){return{read:{},decisions:{},ack:!1,name:"",role:""}}function qn(){let[t,n]=P("intro"),[i,o]=P("results"),[a,r]=P([]),[c,p]=P({repos:[],types:[{ma:"khong_ro",ten:"Ch\u01B0a r\xF5"}],ai:"B\u1ED9 quy t\u1EAFc + AI"}),[h,l]=P(""),[d,u]=P(""),s=V(!1),m=V(null),f=a[0],x=["C1","C2","C3"].includes(t);L(()=>{Ze();async function g(){try{let w=await H("/api/health"),[T,q]=await Promise.allSettled([H("/api/demo-repos"),H("/api/options")]),F=T.value?.repos||[];(!T.value||!q.value)&&l("M\u1ED9t s\u1ED1 t\xF9y ch\u1ECDn ch\u01B0a t\u1EA3i \u0111\u01B0\u1EE3c. T\u1EA3i l\u1EA1i trang \u0111\u1EC3 th\u1EED l\u1EA1i."),p({ready:!0,repos:F,types:q.value?.loai_hinh||c.types,maxZipMB:q.value?.max_zip_mb,defaultDemo:F.find(O=>O.id==="repo_c")?.id||F[0]?.id,ai:w.model.provider==="fake"?"B\u1ED9 quy t\u1EAFc + AI m\xF4 ph\u1ECFng":"B\u1ED9 quy t\u1EAFc + AI"})}catch(w){l(w.message),p({...c,failed:!0})}}g()},[]),he(()=>{let g=document.getElementById((x?"detail":t)+"-heading");g&&(document.title=g.textContent+" \xB7 LexFlow",t!=="intro"&&g.focus({preventScroll:!0}),window.scrollTo(0,0))},[t,f?.version]),he(()=>{h&&document.getElementById("error").scrollIntoView({block:"nearest"}),d&&document.querySelector(".monitor.scanning")?.scrollIntoView({block:"nearest"})},[h,d]);function v(g){s.current||(["C1","C2","C3"].includes(g)&&!x&&o(t),l(""),n(g))}function b(g){r(w=>[g,...w.filter(T=>T.scan.session_id!==g.scan.session_id)].slice(0,5))}async function _(g,w){if(!s.current){s.current=!0,l(""),u(g);try{await w()}catch(T){l(T.message)}finally{s.current=!1,u("")}}}function A(g,w,T){_("\u0110ang qu\xE9t\u2026",async()=>{let q=g?.elements,F=g?oe(q.entity,q.subjects):{},O=g?tn(w,g,c.maxZipMB):{demo_repo:"repo_c"};w==="json"&&F.loai_hinh==="khong_ro"&&delete F.loai_hinh;let ke=await H("/api/scan",{...O,...F,che_do:T});b({scan:ke,name:on(ke),version:0,time:new Date().toLocaleTimeString("vi-VN"),review:fn(),business:{loai_hinh:F.loai_hinh??O.case?.loai_hinh,so_chu_the_luy_ke:F.so_chu_the_luy_ke??O.case?.so_chu_the_luy_ke}}),n("preview")})}function S(g,w={}){return H("/api/sessions/"+encodeURIComponent(f.scan.session_id)+"/"+g,w)}function I(){if(f.result)return v("results");_("\u0110ang ph\xE2n t\xEDch\u2026",async()=>{let g=await S("analyze");b({...f,result:g}),n("results")})}function U(g){_("\u0110ang c\u1EADp nh\u1EADt\u2026",async()=>{let w=await S("business",g);b({...f,result:w,business:g,version:f.version+1,review:fn(),draft:null})})}function j(g){s.current||b({...f,review:{...f.review,...g},draft:null})}function B(){_("\u0110ang t\u1EA1o b\u1EA3n nh\xE1p\u2026",async()=>{let g=await S("confirm"),{name:w,role:T,decisions:q}=f.review;b({...f,draft:{...g,name:w.trim(),role:T,decisions:q,time:new Date().toLocaleString("vi-VN")}}),n("draft")})}return e(N,{children:[e($e,{}),e("a",{class:"skip",href:"#main",children:"\u0110\u1EBFn n\u1ED9i dung ch\xEDnh"}),e("header",{class:"topbar",children:e("div",{class:"shell topbar-inner",children:[e("a",{class:"brand",href:"/",onClick:g=>{g.preventDefault(),v("intro")},children:[e("span",{class:"brand-mark","aria-hidden":"true"}),"LexFlow"]}),e("nav",{class:"tools","aria-label":"C\xF4ng c\u1EE5",children:[e("button",{id:"new-scan",disabled:!!d,onClick:()=>v("source"),children:"Qu\xE9t m\u1EDBi"}),e("button",{id:"recent",disabled:!!d,onClick:()=>m.current.showModal(),children:"L\u1ECBch s\u1EED phi\xEAn"}),e("button",{id:"guide",onClick:()=>document.getElementById("scope").showModal(),children:"Ph\u1EA1m vi r\xE0 so\xE1t"})]}),e("span",{class:"connection",id:"connection",role:"status","data-state":c.ready?"online":"offline",children:c.ready?"API \u0111\xE3 k\u1EBFt n\u1ED1i":c.failed?"API ch\u01B0a k\u1EBFt n\u1ED1i":"\u0110ang k\u1EBFt n\u1ED1i API"})]})}),e("main",{class:"shell",id:"main",tabIndex:"-1",children:[e("p",{id:"status",class:"sr-only",role:"status",children:d}),h&&e("p",{class:"message error",role:"alert",id:"error",children:h}),e(Je,{hidden:t!=="intro",start:()=>v("source"),canDemo:c.defaultDemo==="repo_c",demo:()=>{v("source"),A(null,"demo","rule")}}),e(sn,{visible:t==="source",config:c,pending:t==="source"?d:"",submit:A}),t==="preview"&&e(ln,{session:f,go:v,analyze:I,pending:d}),t==="results"&&e(dn,{session:f,config:c,go:v,update:U,pending:d}),x&&e(un,{session:f,group:t,origin:i,go:v,change:j}),t==="review"&&e(mn,{session:f,change:j,go:v,confirm:B,pending:d}),t==="draft"&&e(hn,{session:f,go:v}),e("dialog",{ref:m,id:"history","aria-labelledby":"history-title",children:[e("form",{method:"dialog",children:e("button",{children:"\u0110\xF3ng"})}),e("h2",{id:"history-title",children:"L\u1ECBch s\u1EED phi\xEAn"}),e("p",{class:"hint",children:"T\u1ED1i \u0111a 5 l\u01B0\u1EE3t qu\xE9t g\u1EA7n nh\u1EA5t trong th\u1EBB n\xE0y. T\u1EA3i l\u1EA1i trang s\u1EBD x\xF3a danh s\xE1ch."}),e("div",{id:"records",children:[!a.length&&e("p",{children:"Ch\u01B0a c\xF3 l\u01B0\u1EE3t qu\xE9t n\xE0o."}),a.map(g=>e("button",{onClick:()=>{m.current.close(),b(g),v(g.draft?"draft":g.result?"results":"preview")},children:[g.name," \xB7 ",g.time]}))]})]})]})]})}Me(e(qn,{}),document.getElementById("root"));})();
