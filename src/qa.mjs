import { homedir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const kit = process.env.QA_KIT || join(homedir(), 'projects', 'qa-kit');
export const { open } = await import(pathToFileURL(join(kit, 'index.mjs')).href);
