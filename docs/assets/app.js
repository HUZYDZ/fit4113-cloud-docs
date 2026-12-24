'use strict';
const $ = id => document.getElementById(id);
const lessons = window.lessons;
function read(key,fallback) {
  try { return JSON.parse(localStorage.getItem('cloudnote:'+key)) ?? fallback; } catch {return fallback;}
}
function write(key,value) {
  try { localStorage.setItem('cloudnote:'+key,JSON.stringify(value)); return true; } catch { return false; }
}
let saved = new Set(read('saved',[]));
document.documentElement.dataset.theme = read('theme','light');
$('theme').onclick = () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme=next; write('theme',next);
};
function menu(state){
  $('mainnav').classList.toggle('open',state);
  $('menu').setAttribute('aria-expanded',String(state));
}
$('menu').onclick=()=>menu(!$('mainnav').classList.contains('open'));
$('mainnav').onclick=()=>menu(false);
function normalized(str){ return str.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/\s+/g,' ').trim(); }
function updateResults(){
  const term=normalized($('query').value);
  const bookmarks=$('query').hidden;
  const hits=lessons.filter(l=>bookmarks ? saved.has(l.url) : normalized(l.text).includes(term));
  hits.sort((a,b)=> Number(normalized(b.title).includes(term))-Number(normalized(a.title).includes(term)));
  const list=$('results');
  list.replaceChildren();
  if(!hits.length) list.textContent=bookmarks?'Chưa có bài đã lưu. Mở một bài rồi chọn “Lưu bài”.':'Chưa tìm thấy bài phù hợp. Thử một từ khóa ngắn hơn.';
  for(const l of hits){
    const a=document.createElement('a'); a.className='row'; a.href=l.url;
    const n=document.createElement('span'); n.className='num'; n.textContent=l.number.padStart(2,'0');
    a.append(n,l.title); list.append(a);
  }
}
function showBox(bookmarks){
  $('box-title').textContent=bookmarks?'Bài đã lưu':'Tìm bài học';
  $('query').hidden=bookmarks; $('query').value='';
  saved=new Set(read('saved',Array.from(saved))); updateResults();
  $('box').showModal();
  if(!bookmarks) $('query').focus();
}
$('close').onclick=()=>$('box').close();
$('box').onclick=e=>{ if(e.target===$('box')){
  const r=e.target.getBoundingClientRect();
  if(e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom) e.target.close();
}};
$('search').onclick=()=>showBox(false);
$('saved').onclick=()=>showBox(true);
$('query').oninput=updateResults;
$('query').onkeydown=e=>{if(e.key==='Enter') $('results').querySelector('a')?.click();};
document.addEventListener('keydown',e=>{
  if(e.key==='Escape') menu(false);
  if((e.ctrlKey||e.metaKey) && e.key.toLowerCase()==='k'){e.preventDefault();showBox(false);}
});
const save=$('save');
if(save){
  const url=save.dataset.url;
  write('last',url);
  function refresh(){
    save.setAttribute('aria-pressed',String(saved.has(url)));
    save.querySelector('span').textContent=saved.has(url)?'Đã lưu':'Lưu bài';
  }
  refresh();
  save.onclick=()=>{
    saved=new Set(read('saved',Array.from(saved)));
    if(saved.has(url))saved.delete(url);else saved.add(url);
    const ok=write('saved',Array.from(saved));refresh();
    if(!ok)save.querySelector('span').textContent='Trình duyệt đang chặn lưu';
  };
}
if($('begin')){
  const last=lessons.find(l=>l.url===read('last',null));
  if(last){$('begin').href=last.url;$('begin').querySelector('span').textContent='Học tiếp bài '+last.number;}
}
const questions=[
['Bạn cần tự cài bản vá hệ điều hành cho máy chủ thực hành. Mô hình nào phù hợp?', ['SaaS','IaaS','PaaS'],1,'IaaS cho phép nhóm quản trị hệ điều hành trên máy ảo.'],
['Vì sao một trang học liệu tĩnh có thể hoạt động mà không cần máy chủ Python riêng?', ['Trình duyệt tự dịch mọi tệp Markdown','Azure lưu bài trong Git','MkDocs đã tạo sẵn HTML trước khi triển khai'],2,'Python được dùng ở bước dựng. Trình duyệt nhận các tệp tĩnh.'],
['Hai giảng viên cùng cập nhật một bài. Cách nào hỗ trợ kiểm duyệt tốt nhất?', ['Mở Pull Request kèm địa chỉ xem trước','Đẩy trực tiếp lên main','Chia sẻ một tài khoản quản trị'],0,'Pull Request lưu thảo luận, thay đổi và quyết định của người duyệt.'],
['Một liên kết nội bộ dẫn tới tệp đã bị xóa. Điều gì nên xảy ra?', ['Bỏ qua vì trang chính vẫn mở được','Chặn triển khai và báo vị trí lỗi','Cấp quyền ghi cho người đọc'],1,'Kiểm tra liên kết phải thất bại trước khi xuất bản.'],
['Bạn phát hiện mã triển khai xuất hiện trong lịch sử Git. Việc đầu tiên cần làm là gì?', ['Đổi tên kho','Xóa dòng đó ở phiên bản mới nhất','Thu hồi hoặc thay mã đã lộ'],2,'Mã cũ vẫn có thể bị đọc trong lịch sử kho.'],
['Khi một Pull Request đang chờ duyệt, sinh viên đọc bản nào ở URL chính?', ['Bản đã phát hành gần nhất','Bản nháp vừa đẩy lên','Trang báo bảo trì'],0,'Bản nháp có địa chỉ riêng và chưa được phát hành lên trang chính.'],
['Một phép đo có 300 phản hồi hợp lệ liên tiếp. Kết luận nào phù hợp?', ['Trang luôn sẵn sàng 100%','Chưa ghi nhận lỗi trong 300 mẫu','Dịch vụ không còn giới hạn sử dụng'],1,'Lấy mẫu có giới hạn về thời gian và tần suất.'],
['Sau khi gộp nhầm một ví dụ sai, nhóm nên làm gì?', ['Xóa cả nhóm tài nguyên','Ghi đè lịch sử nhánh chính','Hoàn nguyên trên nhánh mới rồi gửi duyệt'],2,'Quy trình hoàn nguyên vẫn giữ lịch sử và kiểm soát phát hành.']
];
function quiz(){
  let right=0,answered=0;
  const score=()=>{$('score').textContent='Đã trả lời '+answered+'/'+questions.length+' · Đúng '+right;};
  score();$('quiz').replaceChildren();
  questions.forEach(([prompt,answers,key,explain],i)=>{
    const block=document.createElement('section'), h=document.createElement('h3'), note=document.createElement('p');
    h.textContent=(i+1)+'. '+prompt;block.append(h);note.className='feedback';note.setAttribute('aria-live','polite');
    answers.forEach((answer,j)=>{
      const b=document.createElement('button');b.className='answer';b.textContent='ABC'[j]+'. '+answer;
      b.onclick=()=>{
        const all=block.querySelectorAll('button');all.forEach(el=>el.disabled=true);
        all[key].classList.add('correct');
        if(j===key) right++; else b.classList.add('wrong');
        answered++;score();note.textContent=(j===key?'Chính xác. ':'Đáp án đúng là '+'ABC'[key]+'. ')+explain;
      };
      block.append(b);
    });
    block.append(note);$('quiz').append(block);
  });
}
if($('quiz')){quiz();$('reset').onclick=()=>{quiz();window.scrollTo(0,0);};}
