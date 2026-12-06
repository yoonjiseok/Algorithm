
select sum(SCORE) as score, hg.EMP_NO, he.EMP_NAME, he.POSITION, he.EMAIL
from HR_GRADE hg
join HR_EMPLOYEES he on
hg.EMP_NO = he.EMP_NO
group by EMP_NO
order by score desc
limit 1