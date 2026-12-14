## 📅 3‑Day Study Plan – Cloud Computing Basics  

| Day | Goal | Topics & Activities | Time Estimate |
|-----|------|----------------------|---------------|
| **Day 1** | Understand **IaaS** and the role of **VM images** | 1. Read a short article or watch a 10‑minute video on Infrastructure‑as‑a‑Service.  <br>2. Learn how a user picks a VM image (OS + pre‑installed software).  <br>3. Hands‑on: In a free cloud sandbox (e.g., AWS Free Tier, Azure Lab, or Google Cloud Qwiklabs), launch a small VM from a public image.  <br>4. Write a 2‑sentence summary: *Why does IaaS rely on VM images?* | 1‑2 h |
| **Day 2** | Explore **virtualization benefits** and **hypervisor functions** | 1. Review the concept: a VM captures the whole OS state and can be saved as a file.  <br>2. Diagram exercise: Sketch how a hypervisor sits between hardware and multiple VMs.  <br>3. Watch a 5‑minute demo of “save, restore, clone, encrypt” operations on a VM.  <br>4. Quick quiz: List two reliability advantages that come from VM replication (e.g., hot‑standby). | 1‑2 h |
| **Day 3** | Learn **security considerations** for cloud‑based VMs | 1. Read a short security‑focused blog post on VM image repositories.  <br>2. Identify three common risks: poor access control, missing integrity checks, absent digital signatures.  <br>3. Practice: In the sandbox from Day 1, check the permissions on the image you launched and note any “open” settings.  <br>4. Write a 3‑bullet checklist you would give to a cloud admin to harden VM images. | 1‑2 h |

> **Tip:** After each day, spend 5‑10 minutes reviewing your notes and testing yourself with the quiz below.  

---

## 📝 5‑Question Quiz (with Answers)

| # | Question | Answer |
|---|----------|--------|
| 1 | In an IaaS model, what does the user typically select to start a new virtual machine? | A pre‑configured **VM image** (operating system + optional software). |
| 2 | How does virtualization enable the “hot‑standby” reliability feature for cloud services? | By **replicating** a running VM’s state (saved as a file) and keeping a copy ready to take over instantly if the primary VM fails. |
| 3 | Name two operations that a hypervisor can perform on VMs to improve security or management. | **Save/restore**, **clone**, **encrypt**, and **isolate** VMs (any two of these). |
| 4 | List one major security risk associated with cloud‑delivered VM images. | **Poor access control** to the image repository (or lack of integrity verification / missing digital signatures). |
| 5 | Why is a digital signature important for a VM image in the cloud? | It **verifies the image’s integrity and authenticity**, ensuring the VM hasn’t been tampered with before it’s deployed. |

---  

**Good luck!** Review the material, try the hands‑on steps, and retake the quiz until you can answer all questions confidently. 🎓