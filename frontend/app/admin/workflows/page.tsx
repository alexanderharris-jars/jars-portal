"use client";
import { useState, useEffect } from 'react';
import { useSession } from 'next-auth/react';

export default function WorkflowBuilder() {
  const { data: session } = useSession();
  const [data, setData] = useState({ templates: [], roles: [], depts: [], platforms: [], taskRoles: [] });
  const [filter, setFilter] = useState('onboard');
  const [search, setSearch] = useState('');
  const [selectedTask, setSelectedTask] = useState<any>(null);
  const [isEditing, setIsEditing] = useState(false);
  const [form, setForm] = useState<any>({});
  const [lastClickedIndex, setLastClickedIndex] = useState<number | null>(null);

  const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:5000';

  useEffect(() => { if (session) loadData(); }, [session]);

  const loadData = async () => {
    const headers = { Authorization: `Bearer ${(session as any).accessToken}` };
    try {
      const [t, r, d, p, tr] = await Promise.all([
        fetch(`${apiUrl}/api/task-templates`, { headers }).then(res=>res.json()),
        fetch(`${apiUrl}/api/roles`, { headers }).then(res=>res.json()),
        fetch(`${apiUrl}/api/departments`, { headers }).then(res=>res.json()),
        fetch(`${apiUrl}/api/platforms`, { headers }).then(res=>res.json()),
        fetch(`${apiUrl}/api/task-templates/roles`, { headers }).then(res=>res.json()).catch(()=>[])
      ]);
      setData({ templates: t, roles: r, depts: d, platforms: p, taskRoles: tr || [] });
    } catch (e) { console.error(e); }
  };

  const handleSave = async (e: any) => {
    e.preventDefault();
    const url = form.id ? `${apiUrl}/api/task-templates/${form.id}` : `${apiUrl}/api/task-templates`;
    await fetch(url, {
      method: form.id ? 'PUT' : 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${(session as any).accessToken}` },
      body: JSON.stringify({ ...form, condition_role_id: null })
    });
    setIsEditing(false);
    loadData();
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Delete task template?')) return;
    await fetch(`${apiUrl}/api/task-templates/${id}`, { method: 'DELETE', headers: { Authorization: `Bearer ${(session as any).accessToken}` } });
    setSelectedTask(null);
    loadData();
  };

  const toggleRole = async (roleId: number, index: number, event: React.MouseEvent) => {
    if (!selectedTask) return;
    const assigned = data.taskRoles.filter((tr:any) => tr.template_id === selectedTask.id).map((tr:any) => tr.role_id);
    if (selectedTask.condition_role_id && !assigned.includes(selectedTask.condition_role_id)) assigned.push(selectedTask.condition_role_id);
    
    let newRoles = [...assigned];
    
    if (event.shiftKey && lastClickedIndex !== null) {
      const start = Math.min(lastClickedIndex, index);
      const end = Math.max(lastClickedIndex, index);
      const rolesInRange = data.roles.slice(start, end + 1);
      const isAssigning = !assigned.includes(roleId);
      
      rolesInRange.forEach((r: any) => {
        if (isAssigning && !newRoles.includes(r.id)) newRoles.push(r.id);
        else if (!isAssigning && newRoles.includes(r.id)) newRoles = newRoles.filter(id => id !== r.id);
      });
    } else {
      newRoles = assigned.includes(roleId) ? assigned.filter(id => id !== roleId) : [...assigned, roleId];
    }
    
    setLastClickedIndex(index);
    
    setData(prev => ({...prev, taskRoles: prev.taskRoles.filter((tr:any) => tr.template_id !== selectedTask.id).concat(newRoles.map(rid => ({template_id: selectedTask.id, role_id: rid}))) }));
    
    await fetch(`${apiUrl}/api/task-templates/${selectedTask.id}/roles`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${(session as any).accessToken}` },
      body: JSON.stringify({ role_ids: newRoles })
    });
  };

  const filtered = data.templates.filter((t:any) => t.action_type === filter && t.task_name.toLowerCase().includes(search.toLowerCase()));

  if (!session) return <div className="text-center mt-10 text-red-500 font-bold">Access Denied</div>;

  return (
    <div className="max-w-7xl mx-auto space-y-6">
      <header>
        <h2 className="text-3xl font-black tracking-tight text-gray-900 dark:text-white">Workflow Matrix</h2>
        <p className="text-gray-500">Master-Detail view for Task Automations (Role Assignments)</p>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-4 flex flex-col gap-4">
          <div className="flex bg-gray-100 dark:bg-gray-800 p-1 rounded-lg">
            <button onClick={() => { setFilter('onboard'); setSelectedTask(null); setIsEditing(false); }} className={`flex-1 py-2 text-xs font-bold uppercase rounded ${filter==='onboard'?'bg-white shadow dark:bg-gray-700':''}`}>Onboarding</button>
            <button onClick={() => { setFilter('offboard'); setSelectedTask(null); setIsEditing(false); }} className={`flex-1 py-2 text-xs font-bold uppercase rounded ${filter==='offboard'?'bg-white shadow text-red-600 dark:bg-gray-700':''}`}>Offboarding</button>
          </div>
          <input placeholder="Search tasks..." value={search} onChange={e=>setSearch(e.target.value)} className="w-full px-3 py-2 border rounded-lg dark:bg-gray-900 dark:border-gray-800" />
          
          <div className="border rounded-xl h-[600px] flex flex-col overflow-hidden bg-white dark:bg-gray-900 dark:border-gray-800">
            <div className="p-3 border-b flex justify-between items-center bg-gray-50 dark:bg-gray-800 dark:border-gray-700">
               <span className="text-xs font-bold text-gray-500 uppercase">Tasks ({filtered.length})</span>
               <button onClick={() => { setIsEditing(true); setSelectedTask(null); setForm({action_type: filter, task_name: ''}); }} className="text-xs font-bold hover:underline">+ New</button>
            </div>
            <div className="overflow-y-auto flex-1 p-2 space-y-1">
              {filtered.map((t:any) => (
                <button key={t.id} onClick={() => { setSelectedTask(t); setIsEditing(false); }} className={`w-full text-left p-3 rounded-lg text-sm font-medium transition-all ${selectedTask?.id===t.id?'bg-black text-white shadow-md dark:bg-white dark:text-black':'hover:bg-gray-50 dark:hover:bg-gray-800'}`}>
                  {t.task_name}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="lg:col-span-8">
          <div className="border rounded-xl p-8 min-h-[450px] bg-white dark:bg-gray-900 dark:border-gray-800 shadow-sm">
            {isEditing ? (
              <form onSubmit={handleSave} className="space-y-4">
                <h3 className="text-xl font-bold">{form.id ? 'Edit Task' : 'New Task'}</h3>
                <input placeholder="Task Name" value={form.task_name||''} onChange={e=>setForm({...form, task_name: e.target.value})} className="w-full px-3 py-2 border rounded-lg dark:bg-gray-900 dark:border-gray-700" required />
                <textarea placeholder="Instructions" value={form.task_description||''} onChange={e=>setForm({...form, task_description: e.target.value})} className="w-full px-3 py-2 border rounded-lg h-24 dark:bg-gray-900 dark:border-gray-700" />
                
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 pt-4 border-t dark:border-gray-800">
                  <div>
                    <label className="block text-xs font-bold text-gray-500 uppercase mb-1">State Req</label>
                    <select value={form.condition_state||''} onChange={e=>setForm({...form, condition_state: e.target.value})} className="w-full px-3 py-2 border rounded-lg text-sm dark:bg-gray-900 dark:border-gray-700">
                      <option value="">Universal State</option><option value="AZ">AZ</option><option value="MI">MI</option>
                    </select>
                  </div>
                  <div>
                     <label className="block text-xs font-bold text-gray-500 uppercase mb-1">Dept Req</label>
                     <select value={form.condition_department_id||''} onChange={e=>setForm({...form, condition_department_id: e.target.value})} className="w-full px-3 py-2 border rounded-lg text-sm dark:bg-gray-900 dark:border-gray-700">
                      <option value="">Any Dept</option>{data.depts.map((d:any)=><option key={d.id} value={d.id}>{d.name}</option>)}
                    </select>
                  </div>
                  <div>
                     <label className="block text-xs font-bold text-gray-500 uppercase mb-1">Platform Req</label>
                     <select value={form.condition_platform_id||''} onChange={e=>setForm({...form, condition_platform_id: e.target.value})} className="w-full px-3 py-2 border rounded-lg text-sm dark:bg-gray-900 dark:border-gray-700">
                      <option value="">Any Platform</option>{data.platforms.map((p:any)=><option key={p.id} value={p.id}>{p.name}</option>)}
                    </select>
                  </div>
                </div>
                
                <div className="pt-2">
                  <label className="block text-xs font-bold text-gray-500 uppercase mb-1">ClickUp List ID (Override)</label>
                  <input placeholder="Optional List ID" value={form.clickup_list_id||''} onChange={e=>setForm({...form, clickup_list_id: e.target.value})} className="w-full px-3 py-2 border rounded-lg text-sm dark:bg-gray-900 dark:border-gray-700" />
                </div>
                
                <div className="flex gap-2 pt-4">
                  <button type="submit" className="px-6 py-2 bg-black text-white text-sm font-bold rounded-lg dark:bg-white dark:text-black">Save Task</button>
                  <button type="button" onClick={()=>setIsEditing(false)} className="px-6 py-2 border rounded-lg text-sm font-bold hover:bg-gray-50 dark:hover:bg-gray-800">Cancel</button>
                </div>
              </form>
            ) : selectedTask ? (
              <div className="space-y-6">
                <div className="flex justify-between items-start">
                  <div>
                    <h3 className="text-2xl font-black">{selectedTask.task_name}</h3>
                    <p className="text-gray-500 whitespace-pre-wrap mt-2 text-sm">{selectedTask.task_description || 'No specific instructions.'}</p>
                  </div>
                  <div className="flex gap-2">
                     <button onClick={() => { setForm(selectedTask); setIsEditing(true); }} className="px-3 py-1 border rounded text-xs font-bold hover:bg-gray-50 dark:hover:bg-gray-800">Edit</button>
                     <button onClick={() => handleDelete(selectedTask.id)} className="px-3 py-1 border border-red-200 text-red-600 rounded text-xs font-bold hover:bg-red-50 dark:border-red-900 dark:hover:bg-red-900/30">Delete</button>
                  </div>
                </div>
                
                <div className="pt-6 border-t dark:border-gray-800">
                  <h4 className="text-xs font-black uppercase text-gray-400 mb-6">Role Assignments</h4>
                  {selectedTask.condition_platform_id ? (
                    <div className="p-4 border-2 border-dashed rounded-xl text-center text-sm text-gray-500">Task triggers based strictly on Platform requirement: <span className="font-bold text-black dark:text-white">{data.platforms.find((p:any)=>p.id==selectedTask.condition_platform_id)?.name}</span></div>
                  ) : selectedTask.condition_department_id ? (
                    <div className="p-4 border-2 border-dashed rounded-xl text-center text-sm text-gray-500">Task triggers strictly for Department: <span className="font-bold text-black dark:text-white">{data.depts.find((d:any)=>d.id==selectedTask.condition_department_id)?.name}</span></div>
                  ) : (
                    <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
                      {data.roles.map((r:any, index: number) => {
                        const assigned = data.taskRoles.filter((tr:any) => tr.template_id === selectedTask.id).map((tr:any) => tr.role_id);
                        if (selectedTask.condition_role_id) assigned.push(selectedTask.condition_role_id);
                        const isAssigned = assigned.includes(r.id);
                        return (
                          <button key={r.id} onClick={(e) => toggleRole(r.id, index, e)} className={`p-3 border rounded-xl text-center transition-all select-none ${isAssigned ? 'bg-black text-white dark:bg-white dark:text-black border-transparent shadow-md' : 'bg-gray-50 text-gray-600 dark:bg-gray-800/50 dark:border-gray-700 hover:border-gray-400'}`}>
                            <div className="text-xs font-bold">{r.role_name}</div>
                          </button>
                        );
                      })}
                    </div>
                  )}
                </div>
              </div>
            ) : (
              <div className="h-full flex items-center justify-center text-gray-400 font-bold text-sm tracking-wide">Select a task to view details and assign roles</div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
