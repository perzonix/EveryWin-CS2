from ext.datatypes import *
from functions import memfuncs
import globals
import win32api
import time

def BombTimerThread(SharedBombState, SharedOffsets):
    while True:
        try:
            processHandle = memfuncs.GetProcess("cs2.exe")
            if not processHandle:
                SharedBombState.bombPlanted = False
                SharedBombState.bombTimeLeft = -1
                SharedBombState.bombSite = ""
                time.sleep(1)
                continue

            clientBaseAddress = memfuncs.GetModuleBase(modulename="client.dll", process_object=processHandle)
            if not clientBaseAddress:
                SharedBombState.bombPlanted = False
                SharedBombState.bombTimeLeft = -1
                SharedBombState.bombSite = ""
                time.sleep(1)
                continue


            dwGameRules = getattr(SharedOffsets.offset, "dwGameRules", 0)
            m_bBombPlanted = getattr(SharedOffsets.offset, "m_bBombPlanted", 0)
            dwPlantedC4 = getattr(SharedOffsets.offset, "dwPlantedC4", 0)
            m_nBombSite = getattr(SharedOffsets.offset, "m_nBombSite", 0xEDC)

            was_planted = False
            plant_start_time = 0

            while True:
                gameRule = memfuncs.ProcMemHandler.ReadPointer(processHandle, clientBaseAddress + dwGameRules)
                if not gameRule:
                    SharedBombState.bombPlanted = False
                    SharedBombState.bombTimeLeft = -1
                    SharedBombState.bombSite = ""
                    was_planted = False
                    time.sleep(0.05)
                    continue

                bombPlanted = memfuncs.ProcMemHandler.ReadBool(processHandle, gameRule + m_bBombPlanted)

                if not bombPlanted:
                    SharedBombState.bombPlanted = False
                    SharedBombState.bombTimeLeft = -1
                    SharedBombState.bombSite = ""
                    was_planted = False
                    time.sleep(0.05)
                    continue

                if not was_planted:
                    was_planted = True
                    plant_start_time = time.time()

                    site_str = "A"
                    if dwPlantedC4:
                        planted_c4_ptr = memfuncs.ProcMemHandler.ReadPointer(processHandle, clientBaseAddress + dwPlantedC4)
                        if planted_c4_ptr:
                            c4_node = memfuncs.ProcMemHandler.ReadPointer(processHandle, planted_c4_ptr)
                            if c4_node:
                                site_val = memfuncs.ProcMemHandler.ReadInt(processHandle, c4_node + m_nBombSite)
                                site_str = "B" if site_val == 1 else "A"
                    
                    SharedBombState.bombSite = site_str

                elapsed = time.time() - plant_start_time
                time_left = max(0.0, 40.0 - elapsed)

                if time_left > 0:
                    SharedBombState.bombPlanted = True
                    SharedBombState.bombTimeLeft = round(time_left, 1)
                else:
                    SharedBombState.bombPlanted = False
                    SharedBombState.bombTimeLeft = -1
                    SharedBombState.bombSite = ""
                    was_planted = False

                time.sleep(0.03)

        except Exception:
            try:
                SharedBombState.bombPlanted = False
                SharedBombState.bombTimeLeft = -1
                SharedBombState.bombSite = ""
            except:
                pass
            time.sleep(1)
            continue