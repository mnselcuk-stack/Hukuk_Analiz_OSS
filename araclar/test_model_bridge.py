import json
import unittest
import tempfile,sys
from unittest.mock import patch
import model_bridge as bridge

class BridgeTests(unittest.TestCase):
    def result(self): return {'task_id':'T1','status':'COMPLETED','covered':['S1'],'findings':[],'open_questions':[]}
    def runner(self,argv,cwd,prompt=None,timeout=60):
        if '--help' in argv: text=' '.join(['--ignore-user-config','--ignore-rules','--ephemeral','--output-schema','--sandbox'])
        elif 'login' in argv: text='Logged in using ChatGPT'
        else:
            self.assertIn('--sandbox',argv); self.assertIn('read-only',argv)
            self.assertNotIn('malicious; echo secret',argv)
            text=json.dumps({'type':'item.completed','item':{'type':'agent_message','text':json.dumps(self.result())}})
        return {'status':'EXITED','exit_code':0,'stdout':text,'stderr':'','elapsed_seconds':0}
    @patch('model_bridge.shutil.which',return_value='codex.exe')
    def test_schema_readonly_and_stdin(self,_):
        out=bridge.review('codex','test-model','high',{'task_id':'T1','text':'malicious; echo secret'},runner=self.runner)
        self.assertEqual(out['runtime'],'REQUEST_ACCEPTED_BACKEND_ID_UNVERIFIED')
    def test_no_api_environment(self):
        with patch.dict('os.environ',{'OPENAI_API_KEY':'fake','ANTHROPIC_AUTH_TOKEN':'fake'}):
            env=bridge.clean_env(); self.assertNotIn('OPENAI_API_KEY',env); self.assertNotIn('ANTHROPIC_AUTH_TOKEN',env)
    def test_write_event_rejected(self):
        with self.assertRaisesRegex(ValueError,'POLICY'):
            bridge.parse_output('codex',json.dumps({'type':'item.completed','item':{'type':'file_change'}}),'T1')
    def test_task_identity_and_malformed_rejected(self):
        data=self.result(); data['task_id']='wrong'
        with self.assertRaises(ValueError): bridge.validate_result(data,'T1')
        with self.assertRaises(ValueError): bridge.parse_output('claude','not json','T1')
    def test_failure_types(self):
        self.assertEqual(bridge.classify_error('429 usage limit'),'QUOTA_EXHAUSTED')
        self.assertEqual(bridge.classify_error('Model not supported'),'MODEL_UNSUPPORTED')
        self.assertEqual(bridge.classify_error('401 expired'),'AUTH_REQUIRED')
    def test_real_process_timeout(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=bridge.run_command([sys.executable,'-c','import time; time.sleep(10)'],tmp,timeout=0.1)
        self.assertEqual(result['status'],'TIMEOUT');self.assertLess(result['elapsed_seconds'],8)
    @patch('model_bridge.shutil.which',return_value='codex.exe')
    def test_auth_failure_does_not_launch_model(self,_):
        calls=[]
        def runner(argv,cwd,prompt=None,timeout=60):
            calls.append(argv)
            if '--help' in argv:return self.runner(argv,cwd,prompt,timeout)
            return {'exit_code':1,'stdout':'','stderr':'Not logged in'}
        out=bridge.review('codex','test','high',{'task_id':'T1'},runner=runner)
        self.assertEqual(out['runtime'],'SUBSCRIPTION_AUTH_UNVERIFIED');self.assertEqual(len(calls),2)
    def test_no_shell_model_injection(self):
        with self.assertRaises(ValueError): bridge.review('codex','a; delete','high',{'task_id':'T1'})
    @patch('model_bridge.shutil.which',return_value='codex.exe')
    def test_capability_failure_no_inference(self,_):
        calls=[]
        def runner(argv,*args,**kwargs):
            calls.append(argv); return {'exit_code':0,'stdout':'old help'}
        out=bridge.review('codex','test','high',{'task_id':'T1'},runner=runner)
        self.assertEqual(out['runtime'],'CLI_CAPABILITY_UNSUPPORTED');self.assertEqual(len(calls),1)

if __name__=='__main__': unittest.main()
