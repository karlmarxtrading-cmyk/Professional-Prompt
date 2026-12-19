from browser import *
import runpy
common.E=out/'legacy';common.Y=common.E/'release'
(common.E/'revision').mkdir(exist_ok=True)
shutil.copyfile(root/'evidence/release/source-members.csv',common.Y/'source-members.csv')
for name in sys.argv[2:]:
 print(now(),name,flush=True)
 try:
  sys.argv=['qa/'+name+'.py','pilot']
  if name.startswith('review'):
   common.E=common.R/'evidence'
   import review
   common.E=out/'legacy'
   review.E=common.R/'evidence'
   # Execute an unmodified copy of the new count test with output routed only to the current QA directory.
   dest=review.dump
   def log(p,obj):return dest(out/'legacy/release8/desk-test.json',obj)
   review.dump=log
  runpy.run_path(str(root/'qa'/(name+'.py')),run_name='__main__')
  print('OK',name,flush=True)
 except Exception:traceback.print_exc()

