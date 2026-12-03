"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

from parcel import Parcel

# Write the entire ParcelDesk class below.
class ParcelDesk():
    def __init__(self):
        self._desk = {}
        
        
    def register(self, id: str, owner:str):
        try:
            self._desk = {owner: Parcel(id, owner)}
            return True
        except ValueError as error:
            raise ValueError 
        
        
    def pending_for(self, owner):
        return self._desk.get(owner) if self._desk.get(owner) else []
    
    
    def pickup(self, id, owner):
        pass
    
    
    def history(self):
        if len(self._desk) > 1:
            pass
        else: 
            return []
    
            
    @property
    def find(id) -> str:
        try:
            Parcel.tracking_id
        except KeyError:
            raise KeyError
    
    def __len__(self):
        return len(self._desk)